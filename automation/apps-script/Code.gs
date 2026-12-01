/**
 * DAG Content Publisher — Google Apps Script (terikat ke Sheet "DAG Content Queue (SOP v1.0)")
 * Mengikuti "DAG Studio — Social Media Publishing & Optimization SOP v1.0".
 *
 * Tugas script ini (berjalan di akun Google DAG, bukan di Claude):
 *  1. registerInbox   — tiap 30 menit: catat file baru di folder BAHAN KONTEN ke tab Inbox + buat thumbnail.
 *  2. promoteApproved — saat kolom approval_status diubah ke "approved": draft → scheduled (SOP §6).
 *  3. publishDue      — tiap 5 menit: publikasikan baris approved+scheduled yang jatuh tempo ke IG/FB
 *                       lewat Meta Graph API resmi. TikTok = antrean manual + email pengingat.
 *  4. collectInsights — tiap jam: snapshot 24 jam / 72 jam / 7 hari ke tab Analytics (metrik tak tersedia = kosong/null).
 *
 * Script Properties yang wajib diisi (Project Settings → Script properties):
 *   META_TOKEN   : Page access token jangka panjang (disarankan token System User Meta Business, tidak kedaluwarsa)
 *   PAGE_ID      : ID Halaman Facebook DAG
 *   IG_USER_ID   : ID akun Instagram Bisnis yang terhubung ke Halaman tsb
 *   DRY_RUN      : "true" (default, hanya simulasi & log) → ubah ke "false" setelah uji berhasil
 *   GRAPH_VERSION: opsional, default v21.0
 */

/* ======================== KONFIGURASI ======================== */
const TZ = 'Asia/Jakarta';
const MAX_UPLOAD_BYTES = 48 * 1024 * 1024; // batas aman UrlFetchApp (50 MB)
const STALE_HOURS = 6; // jadwal yang lewat > 6 jam tidak diposting otomatis (hindari tayang di jam salah)

function prop_(k, d) { const v = PropertiesService.getScriptProperties().getProperty(k); return v == null || v === '' ? d : v; }
function graph_() { return 'https://graph.facebook.com/' + prop_('GRAPH_VERSION', 'v21.0'); }
function ver_() { return prop_('GRAPH_VERSION', 'v21.0'); }
function token_() { const t = prop_('META_TOKEN'); if (!t) throw new Error('META_TOKEN belum diisi di Script properties'); return t; }
function dryRun_() { return String(prop_('DRY_RUN', 'true')).toLowerCase() !== 'false'; }
function ss_() { return SpreadsheetApp.getActiveSpreadsheet() || SpreadsheetApp.openById(prop_('SHEET_ID')); }
function sh_(name) { return ss_().getSheetByName(name); }

function settings_() {
  const v = sh_('Config').getRange('A1:C60').getValues();
  const out = {}; let on = false;
  v.forEach(r => { if (r[0] === 'SETTINGS') { on = true; return; } if (on && r[0]) out[String(r[0]).trim()] = String(r[1]).trim(); });
  return out;
}

/* ======================== MENU & SETUP ======================== */
function onOpen() {
  SpreadsheetApp.getUi().createMenu('DAG Otomasi')
    .addItem('1. Pasang pemicu otomatis (sekali saja)', 'setup')
    .addItem('2. Tes koneksi Meta', 'testMeta')
    .addSeparator()
    .addItem('Catat bahan baru sekarang', 'registerInbox')
    .addItem('Proses publikasi jatuh tempo sekarang', 'publishDue')
    .addItem('Ambil insight sekarang', 'collectInsights')
    .addToUi();
}

function setup() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('registerInbox').timeBased().everyMinutes(30).create();
  ScriptApp.newTrigger('publishDue').timeBased().everyMinutes(5).create();
  ScriptApp.newTrigger('collectInsights').timeBased().everyHours(1).create();
  ScriptApp.newTrigger('onEditInstalled').forSpreadsheet(ss_()).onEdit().create();
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('DRY_RUN')) p.setProperty('DRY_RUN', 'true');
  if (!p.getProperty('SHEET_ID')) p.setProperty('SHEET_ID', ss_().getId());
  log_('', '', 'setup', 'ok', 'Pemicu dipasang. DRY_RUN=' + p.getProperty('DRY_RUN'));
  try { SpreadsheetApp.getUi().alert('Pemicu terpasang. DRY_RUN = ' + p.getProperty('DRY_RUN') + '\nCek tab Log.'); } catch (e) {}
}

function testMeta() {
  const page = g_('get', prop_('PAGE_ID'), { fields: 'id,name' });
  const ig = g_('get', prop_('IG_USER_ID'), { fields: 'id,username' });
  const msg = 'Halaman FB: ' + page.name + ' (' + page.id + ')\nInstagram: @' + ig.username + ' (' + ig.id + ')\nDRY_RUN: ' + dryRun_();
  log_('', '', 'test_meta', 'ok', msg.replace(/\n/g, ' | '));
  try { SpreadsheetApp.getUi().alert(msg); } catch (e) {}
}

/* ======================== UTIL ======================== */
function now_() { return new Date(); }
function fmt_(d) { return Utilities.formatDate(d, TZ, 'yyyy-MM-dd HH:mm'); }
function parseWib_(v) {
  if (v instanceof Date) return v;
  const m = String(v || '').match(/(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})/);
  if (!m) return null;
  return new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4] - 7, +m[5]));
}
function log_(cid, platform, action, result, detail) {
  sh_('Log').appendRow([fmt_(now_()), cid || '', platform || '', action, result, String(detail || '').slice(0, 1000)]);
}
function notify_(subject, body) {
  const to = settings_().notify_email || Session.getEffectiveUser().getEmail();
  if (to) MailApp.sendEmail(to, '[DAG Konten] ' + subject, body);
}
function table_(name) {
  const s = sh_(name); const v = s.getDataRange().getValues();
  const h = v[0].map(String); const idx = {}; h.forEach((k, i) => idx[k] = i);
  return { s, v, idx, set(row, key, val) { s.getRange(row + 1, idx[key] + 1).setValue(val); this.v[row][idx[key]] = val; }, get(row, key) { return this.v[row][idx[key]]; } };
}

/* Graph API (token via parameter access_token). */
function g_(method, path, params) {
  let url = path.indexOf('http') === 0 ? path : graph_() + '/' + path;
  const p = Object.assign({}, params || {}, { access_token: token_() });
  const o = { method: method, muteHttpExceptions: true };
  if (method === 'get') url += '?' + Object.keys(p).map(k => encodeURIComponent(k) + '=' + encodeURIComponent(p[k])).join('&');
  else o.payload = p;
  const r = UrlFetchApp.fetch(url, o);
  const txt = r.getContentText() || '{}';
  let j; try { j = JSON.parse(txt); } catch (e) { j = { raw: txt }; }
  if (r.getResponseCode() >= 400 || j.error) throw new Error('Graph ' + r.getResponseCode() + ': ' + (j.error ? (j.error.message + (j.error.error_user_msg ? ' — ' + j.error.error_user_msg : '')) : txt).slice(0, 400));
  return j;
}
/* Unggah biner ke rupload (Reels IG/FB, video story). */
function rupload_(url, blob) {
  const bytes = blob.getBytes();
  const r = UrlFetchApp.fetch(url, { method: 'post', muteHttpExceptions: true, contentType: 'application/octet-stream',
    headers: { Authorization: 'OAuth ' + token_(), offset: '0', file_size: String(bytes.length) }, payload: bytes });
  const txt = r.getContentText();
  if (r.getResponseCode() >= 400) throw new Error('Upload ' + r.getResponseCode() + ': ' + txt.slice(0, 300));
  return txt ? JSON.parse(txt) : {};
}
function blobOf_(fileId) {
  const f = DriveApp.getFileById(fileId);
  if (f.getSize() > MAX_UPLOAD_BYTES) throw new Error('File "' + f.getName() + '" ' + Math.round(f.getSize() / 1048576) + ' MB > 48 MB. Kompres/ekspor ulang (1080p, bitrate lebih rendah).');
  return f.getBlob();
}
function isVideo_(fileId) { return String(DriveApp.getFileById(fileId).getMimeType()).indexOf('video/') === 0; }

/* ======================== 1. INBOX ======================== */
function registerInbox() {
  const st = settings_();
  const t = table_('Inbox');
  const known = {}; t.v.slice(1).forEach(r => known[r[0]] = 1);
  const start = parseWib_((st.inbox_start_date || '2000-01-01') + ' 00:00');
  const skip = [st.otomasi_folder_id].concat(String(st.exclude_folder_ids || '').split(/[,\s]+/)).filter(String);
  const thumbs = st.thumbs_folder_id ? DriveApp.getFolderById(st.thumbs_folder_id) : null;
  const rows = [];
  (function walk(folder, path) {
    const files = folder.getFiles();
    while (files.hasNext()) {
      const f = files.next(); const id = f.getId(); if (known[id]) continue;
      const mime = f.getMimeType();
      let thumbId = '';
      if (thumbs && (mime.indexOf('image/') === 0 || mime.indexOf('video/') === 0)) {
        try { const b = f.getThumbnail(); if (b) thumbId = thumbs.createFile(b.setName(id + '.png')).getId(); } catch (e) {}
      }
      rows.push([id, f.getName(), mime, Math.round(f.getSize() / 104857.6) / 10, fmt_(f.getDateCreated()), path, thumbId,
        f.getDateCreated() < start ? 'backlog' : 'new', '', '']);
    }
    const subs = folder.getFolders();
    while (subs.hasNext()) { const s = subs.next(); if (skip.indexOf(s.getId()) < 0) walk(s, path + '/' + s.getName()); }
  })(DriveApp.getFolderById(st.inbox_folder_id), 'BAHAN KONTEN');
  if (rows.length) {
    t.s.getRange(t.s.getLastRow() + 1, 1, rows.length, rows[0].length).setValues(rows);
    log_('', '', 'register_inbox', 'ok', rows.length + ' file baru dicatat');
  }
  /* Thumbnail video sering belum siap saat diunggah: coba lagi untuk yang kosong. */
  if (thumbs) {
    const t2 = table_('Inbox');
    t2.v.forEach((r, i) => { if (i && !r[6] && /^(image|video)\//.test(r[2]) && (r[7] === 'new')) {
      try { const b = DriveApp.getFileById(r[0]).getThumbnail(); if (b) t2.set(i, 'thumb_id', thumbs.createFile(b.setName(r[0] + '.png')).getId()); } catch (e) {}
    } });
  }
}

/* ======================== 2. PERSETUJUAN ======================== */
function onEditInstalled(e) {
  const s = e.range.getSheet(); if (s.getName() !== 'Queue' || e.range.getRow() < 2) return;
  promoteApproved();
}
function promoteApproved() {
  const st = settings_(); const t = table_('Queue'); const now = now_();
  for (let i = 1; i < t.v.length; i++) {
    const appr = t.get(i, 'approval_status'), pub = t.get(i, 'publish_status'), when = parseWib_(t.get(i, 'scheduled_at'));
    if (!t.get(i, 'content_id')) continue;
    if (appr === 'approved' && (pub === 'draft' || pub === '')) {
      if (!when) { t.set(i, 'notes', 'Isi scheduled_at sebelum dijadwalkan'); continue; }
      if (when < now) { t.set(i, 'notes', 'Jadwal sudah lewat — ubah scheduled_at ke slot berikutnya'); continue; }
      const manual = (t.get(i, 'platform') === 'tiktok' && st.tiktok_mode !== 'api') || /\bMANUAL\b/.test(String(t.get(i, 'notes')));
      t.set(i, 'publish_status', manual ? 'manual_queue' : 'scheduled');
      log_(t.get(i, 'content_id'), t.get(i, 'platform'), 'approve', 'ok', 'Dijadwalkan ' + fmt_(when));
    } else if (appr !== 'approved' && (pub === 'scheduled' || pub === 'manual_queue')) {
      t.set(i, 'publish_status', 'draft');
      log_(t.get(i, 'content_id'), t.get(i, 'platform'), 'unapprove', 'ok', 'Kembali ke draft (status persetujuan: ' + appr + ')');
    }
  }
}

/* ======================== 3. PUBLIKASI ======================== */
function publishDue() {
  const lock = LockService.getScriptLock(); if (!lock.tryLock(5000)) return;
  try {
    promoteApproved();
    const t = table_('Queue'); const now = now_(); let done = 0;
    for (let i = 1; i < t.v.length && done < 3; i++) {
      const cid = t.get(i, 'content_id'); if (!cid || t.get(i, 'approval_status') !== 'approved') continue;
      const status = t.get(i, 'publish_status'), platform = t.get(i, 'platform');
      const when = parseWib_(t.get(i, 'scheduled_at'));
      // lanjutkan Reels yang masih diproses Meta
      if (status === 'publishing' && t.get(i, 'container_id')) { try { finishContainer_(t, i); } catch (e) { fail_(t, i, e); } done++; continue; }
      if (status === 'publishing') { fail_(t, i, new Error('Proses publikasi terputus. Cek dulu di aplikasi apakah sudah tayang (hindari duplikasi), lalu isi platform_post_id atau set ulang ke scheduled.')); continue; }
      if (!when || when > new Date(now.getTime() + 60000)) continue;
      if (status === 'manual_queue') {
        if (String(t.get(i, 'notes')).indexOf('reminder_sent') < 0) { remindManual_(t, i); t.set(i, 'notes', 'reminder_sent ' + fmt_(now)); }
        continue;
      }
      if (status !== 'scheduled') continue;
      if (t.get(i, 'platform_post_id')) { t.set(i, 'publish_status', 'published'); log_(cid, platform, 'skip_duplicate', 'ok', 'platform_post_id sudah ada'); continue; }
      if (now - when > STALE_HOURS * 3600000) { fail_(t, i, new Error('Slot terlewat > ' + STALE_HOURS + ' jam (script tidak berjalan?). Jadwalkan ulang.')); continue; }
      if (dryRun_()) {
        if (String(t.get(i, 'notes')).indexOf('dry_run_ok') < 0) {
          const media = String(t.get(i, 'media_file_ids')).split(/[,\s]+/).filter(String);
          media.forEach(id => blobOf_(id)); // validasi file ada & ukuran
          t.set(i, 'notes', 'dry_run_ok ' + fmt_(now));
          log_(cid, platform, 'dry_run', 'ok', 'Akan memposting ' + t.get(i, 'format') + ' (' + media.length + ' file). Tidak ada yang dikirim ke Meta.');
        }
        continue;
      }
      t.set(i, 'publish_status', 'publishing'); SpreadsheetApp.flush();
      try { publishRow_(t, i); } catch (e) { fail_(t, i, e); }
      done++;
    }
  } finally { lock.releaseLock(); }
}

function fail_(t, i, e) {
  const msg = String(e && e.message || e);
  t.set(i, 'publish_status', 'failed'); t.set(i, 'error', msg);
  t.set(i, 'corrective_action', suggest_(msg));
  log_(t.get(i, 'content_id'), t.get(i, 'platform'), 'publish', 'failed', msg);
  notify_('Gagal publikasi ' + t.get(i, 'content_id'), msg + '\n\nSaran: ' + suggest_(msg) + '\n\nSheet: ' + ss_().getUrl());
}
function suggest_(m) {
  if (/token|OAuth|session|expired|190/i.test(m)) return 'Token Meta tidak valid/kedaluwarsa: buat ulang token System User lalu isi META_TOKEN.';
  if (/permission|200|10\b/i.test(m)) return 'Izin aplikasi kurang: pastikan instagram_content_publish, pages_manage_posts, pages_read_engagement disetujui.';
  if (/MB|size|large/i.test(m)) return 'Kompres file (≤ 48 MB) lalu jalankan ulang.';
  if (/aspect|ratio|resolution/i.test(m)) return 'Cek rasio: 4:5 (1080×1350) untuk feed, 9:16 (1080×1920) untuk Reels/Story.';
  if (/Slot terlewat/.test(m)) return 'Ubah scheduled_at ke slot berikutnya lalu set publish_status = scheduled.';
  return 'Periksa pesan error, perbaiki, lalu ubah publish_status kembali ke "scheduled".';
}

function publishRow_(t, i) {
  const platform = t.get(i, 'platform'), format = t.get(i, 'format'), caption = String(t.get(i, 'caption') || '');
  const media = String(t.get(i, 'media_file_ids')).split(/[,\s]+/).filter(String);
  if (!media.length) throw new Error('media_file_ids kosong');
  let res;
  if (platform === 'instagram') res = publishIG_(t, i, format, caption, media);
  else if (platform === 'facebook') res = publishFB_(format, caption, media);
  else throw new Error('Platform ' + platform + ' tidak dipublikasikan via API (mode manual).');
  if (res && res.pending) return; // Reels sedang diproses; dilanjutkan run berikutnya
  done_(t, i, res.id, res.permalink);
}
function done_(t, i, id, permalink) {
  t.set(i, 'platform_post_id', String(id)); t.set(i, 'permalink', permalink || '');
  t.set(i, 'published_at', fmt_(now_())); t.set(i, 'publish_status', 'published'); t.set(i, 'error', ''); t.set(i, 'container_id', '');
  log_(t.get(i, 'content_id'), t.get(i, 'platform'), 'publish', 'published', 'ID ' + id + ' ' + (permalink || ''));
}

/* Foto → URL publik sementara via unggahan tak-terbit di Halaman FB (IG mensyaratkan image_url). */
function imageUrl_(fileId) {
  const ph = g_('post', prop_('PAGE_ID') + '/photos', { source: blobOf_(fileId), published: 'false' });
  const info = g_('get', ph.id, { fields: 'images' });
  return info.images && info.images[0] && info.images[0].source;
}

function publishIG_(t, i, format, caption, media) {
  const ig = prop_('IG_USER_ID'); let creation;
  if (format === 'reel' || (format === 'story' && isVideo_(media[0]))) {
    const c = g_('post', ig + '/media', format === 'reel'
      ? { media_type: 'REELS', upload_type: 'resumable', caption: caption, share_to_feed: 'true' }
      : { media_type: 'STORIES', upload_type: 'resumable' });
    rupload_('https://rupload.facebook.com/ig-api-upload/' + ver_() + '/' + c.id, blobOf_(media[0]));
    t.set(i, 'container_id', c.id);
    return finishContainer_(t, i, true);
  }
  if (format === 'story') {
    creation = g_('post', ig + '/media', { media_type: 'STORIES', image_url: imageUrl_(media[0]) }).id;
  } else if (media.length === 1) {
    if (isVideo_(media[0])) throw new Error('Video untuk IG gunakan format reel.');
    creation = g_('post', ig + '/media', { image_url: imageUrl_(media[0]), caption: caption }).id;
  } else {
    const kids = media.slice(0, 10).map(id => {
      if (isVideo_(id)) throw new Error('Carousel otomatis hanya mendukung foto.');
      return g_('post', ig + '/media', { image_url: imageUrl_(id), is_carousel_item: 'true' }).id;
    });
    creation = g_('post', ig + '/media', { media_type: 'CAROUSEL', children: kids.join(','), caption: caption }).id;
  }
  waitContainer_(creation, 60);
  const pub = g_('post', ig + '/media_publish', { creation_id: creation });
  const pl = g_('get', pub.id, { fields: 'permalink' });
  return { id: pub.id, permalink: pl.permalink };
}
function waitContainer_(id, seconds) {
  const end = Date.now() + seconds * 1000;
  while (Date.now() < end) {
    const s = g_('get', id, { fields: 'status_code,status' });
    if (s.status_code === 'FINISHED') return true;
    if (s.status_code === 'ERROR' || s.status_code === 'EXPIRED') throw new Error('Container ' + s.status_code + ': ' + (s.status || ''));
    Utilities.sleep(4000);
  }
  return false;
}
/* Dipanggil langsung setelah upload Reels, dan pada run berikutnya selama status "publishing". */
function finishContainer_(t, i, first) {
  const id = t.get(i, 'container_id');
  if (!waitContainer_(id, first ? 90 : 30)) { log_(t.get(i, 'content_id'), 'instagram', 'processing', 'pending', 'Meta masih memproses video'); return { pending: true }; }
  const pub = g_('post', prop_('IG_USER_ID') + '/media_publish', { creation_id: id });
  const pl = g_('get', pub.id, { fields: 'permalink' });
  if (first) return { id: pub.id, permalink: pl.permalink };
  done_(t, i, pub.id, pl.permalink);
}

function publishFB_(format, caption, media) {
  const page = prop_('PAGE_ID');
  if (format === 'reel' || (format === 'story' && isVideo_(media[0]))) {
    const edge = format === 'reel' ? '/video_reels' : '/video_stories';
    const st = g_('post', page + edge, { upload_phase: 'start' });
    rupload_(st.upload_url || ('https://rupload.facebook.com/video-upload/' + ver_() + '/' + st.video_id), blobOf_(media[0]));
    const fin = g_('post', page + edge, format === 'reel'
      ? { upload_phase: 'finish', video_id: st.video_id, video_state: 'PUBLISHED', description: caption }
      : { upload_phase: 'finish', video_id: st.video_id });
    const id = fin.post_id || st.video_id;
    return { id: id, permalink: 'https://www.facebook.com/' + id };
  }
  if (format === 'story') {
    const ph = g_('post', page + '/photos', { source: blobOf_(media[0]), published: 'false' });
    const s = g_('post', page + '/photo_stories', { photo_id: ph.id });
    return { id: s.post_id || ph.id, permalink: '' };
  }
  // album / foto
  const params = { message: caption };
  media.slice(0, 10).forEach((id, k) => {
    if (isVideo_(id)) throw new Error('Album otomatis hanya mendukung foto; gunakan format reel untuk video.');
    const ph = g_('post', page + '/photos', { source: blobOf_(id), published: 'false' });
    params['attached_media[' + k + ']'] = JSON.stringify({ media_fbid: ph.id });
  });
  const post = g_('post', page + '/feed', params);
  let link = ''; try { link = g_('get', post.id, { fields: 'permalink_url' }).permalink_url; } catch (e) {}
  return { id: post.id, permalink: link };
}

function remindManual_(t, i) {
  const ids = String(t.get(i, 'media_file_ids')).split(/[,\s]+/).filter(String);
  const links = ids.map(id => 'https://drive.google.com/file/d/' + id + '/view').join('\n');
  notify_('Waktunya posting manual ' + t.get(i, 'platform') + ' — ' + t.get(i, 'content_id'),
    'Jadwal: ' + t.get(i, 'scheduled_at') + ' WIB\nFormat: ' + t.get(i, 'format') + '\n\nMedia:\n' + links +
    '\n\nCaption:\n' + t.get(i, 'caption') +
    '\n\nSetelah terbit: isi platform_post_id / permalink di Sheet lalu ubah publish_status = published.\n' + ss_().getUrl());
  log_(t.get(i, 'content_id'), t.get(i, 'platform'), 'manual_reminder', 'sent', 'Email pengingat dikirim');
}

/* ======================== 4. INSIGHTS ======================== */
const WINDOWS = [['24h', 24], ['72h', 72], ['7d', 168]];
function collectInsights() {
  if (dryRun_() || !prop_('META_TOKEN')) return;
  const q = table_('Queue'); const a = table_('Analytics'); const have = {};
  a.v.slice(1).forEach(r => have[r[0] + '|' + r[3]] = 1);
  const now = now_(); let n = 0;
  for (let i = 1; i < q.v.length && n < 20; i++) {
    if (q.get(i, 'publish_status') !== 'published') continue;
    const platform = q.get(i, 'platform'); if (platform !== 'instagram' && platform !== 'facebook') continue;
    const pubAt = parseWib_(q.get(i, 'published_at')); const id = String(q.get(i, 'platform_post_id')); if (!pubAt || !id) continue;
    const age = (now - pubAt) / 3600000;
    WINDOWS.forEach(([w, h]) => {
      const key = q.get(i, 'content_id') + '|' + w;
      if (have[key] || age < h || n >= 20) return;
      const m = platform === 'instagram' ? igMetrics_(id, q.get(i, 'format')) : fbMetrics_(id, q.get(i, 'format'));
      const basis = m.reach != null ? 'reach' : (m.views != null ? 'views' : '');
      const cell = x => x == null ? '' : x;
      a.s.appendRow([q.get(i, 'content_id'), platform, q.get(i, 'format'), w, fmt_(now), false, basis,
        cell(m.reach), cell(m.views), cell(m.likes), cell(m.comments), cell(m.shares), cell(m.saves),
        cell(m.avg_watch_time), cell(m.completion), cell(m.profile_visits), '', '',
        'graph_api' + (age > h + 48 ? ' (terlambat ' + Math.round(age - h) + ' jam)' : '')]);
      have[key] = 1; n++;
    });
  }
  if (n) log_('', '', 'insights', 'ok', n + ' snapshot ditambahkan');
}
/* Setiap metrik diminta terpisah: metrik yang tidak didukung untuk jenis media tsb dibiarkan null (SOP §7). */
function metric_(id, edge, name) {
  try { const r = g_('get', id + '/' + edge, { metric: name }); const d = r.data && r.data[0];
    if (!d) return null; const v = d.values ? d.values[0].value : d.total_value ? d.total_value.value : null;
    return typeof v === 'number' ? v : null; } catch (e) { return null; }
}
function igMetrics_(id, format) {
  const m = {};
  m.reach = metric_(id, 'insights', 'reach');
  m.views = metric_(id, 'insights', 'views');
  m.likes = metric_(id, 'insights', 'likes');
  m.comments = metric_(id, 'insights', 'comments');
  m.shares = metric_(id, 'insights', 'shares');
  m.saves = metric_(id, 'insights', 'saved');
  m.profile_visits = metric_(id, 'insights', 'profile_visits');
  if (format === 'reel') { const ms = metric_(id, 'insights', 'ig_reels_avg_watch_time'); m.avg_watch_time = ms == null ? null : Math.round(ms / 100) / 10; }
  return m;
}
function fbMetrics_(id, format) {
  const m = {};
  if (format === 'reel') {
    m.views = metric_(id, 'video_insights', 'blue_reels_play_count');
    m.reach = metric_(id, 'video_insights', 'post_impressions_unique');
    const ms = metric_(id, 'video_insights', 'post_video_avg_time_watched'); m.avg_watch_time = ms == null ? null : Math.round(ms / 100) / 10;
  } else {
    m.reach = metric_(id, 'insights', 'post_impressions_unique');
    m.views = metric_(id, 'insights', 'post_media_view');
  }
  try {
    const f = g_('get', id, { fields: 'reactions.summary(true).limit(0),comments.summary(true).limit(0),shares' });
    m.likes = f.reactions && f.reactions.summary ? f.reactions.summary.total_count : null;
    m.comments = f.comments && f.comments.summary ? f.comments.summary.total_count : null;
    m.shares = f.shares ? f.shares.count : null;
  } catch (e) {}
  return m;
}
