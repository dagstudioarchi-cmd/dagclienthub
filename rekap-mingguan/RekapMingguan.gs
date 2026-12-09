/**
 * DAG Studio — Rekap Mingguan Belanja vs Progres Lapangan
 * Tempel sebagai file BARU (RekapMingguan.gs) di project Apps Script "DAG BUDGET CONTROL v2".
 * Tidak mengubah Code.gs yang sudah ada dan tidak mengubah tab Nota/Absensi/Borongan (hanya dibaca).
 *
 * Sumber data (sheet yang sama dengan Budget Inventor):
 *   Material = tab Nota (kolom Tanggal, Proyek, Total)
 *   Upah     = tab Absensi (kolom Jumlah) + tab Borongan (kolom Total)
 *   Anggaran + Progres lapangan = tab "Anggaran" (diisi manual, dibuat otomatis oleh setupRekap)
 * Hasil: tab "RekapMingguan" (riwayat, 1 baris per proyek per minggu) + email ringkasan tiap Senin.
 */

var RK = {
  TZ: "Asia/Jakarta",
  TAB_ANGGARAN: "Anggaran",
  TAB_REKAP: "RekapMingguan",
  TOLERANSI_KUNING: 10,   // selisih (poin %) belanja - progres: <=10 hijau
  TOLERANSI_MERAH: 20,    // >10..20 kuning, >20 merah
  EMAIL: ""               // kosong = email pemilik script; isi untuk mengganti/menambah, pisahkan dengan koma
};

/* ===== Setup sekali jalan ===== */
function setupRekap() {
  var ss = SpreadsheetApp.openById(SHEET_ID);       // SHEET_ID sudah didefinisikan di Code.gs
  var ang = ss.getSheetByName(RK.TAB_ANGGARAN);
  if (!ang) {
    ang = ss.insertSheet(RK.TAB_ANGGARAN);
    ang.appendRow(["Proyek", "Anggaran Material", "Anggaran Upah", "Progres Lapangan (%)", "Progres Diupdate (tanggal)", "Catatan"]);
    ang.setFrozenRows(1);
    var pr = ss.getSheetByName("Proyek");
    if (pr && pr.getLastRow() > 1) {
      var names = pr.getRange(2, 1, pr.getLastRow() - 1, 2).getValues();
      names.forEach(function (r) { if (r[0] && r[1] !== "Selesai") ang.appendRow([r[0], "", "", "", "", ""]); });
    }
    ang.getRange("B:C").setNumberFormat("#,##0");
    ang.getRange("D:D").setNumberFormat("0.0");
  }
  if (!ss.getSheetByName(RK.TAB_REKAP)) {
    var rk = ss.insertSheet(RK.TAB_REKAP);
    rk.appendRow(RK_HEADER);
    rk.setFrozenRows(1);
  }
  // trigger tiap Senin 07:00 WIB (hapus trigger lama dulu agar tidak dobel)
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === "rekapMingguanOtomatis") ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger("rekapMingguanOtomatis").timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(7).inTimezone(RK.TZ).create();
  return "Setup selesai. Isi tab Anggaran (anggaran + progres), lalu jalankan rekapMingguanOtomatis untuk uji.";
}

var RK_HEADER = ["Minggu Mulai", "Minggu Selesai", "Proyek",
  "Material Minggu Ini", "Upah Minggu Ini", "Total Minggu Ini",
  "Material s.d. Kini", "Upah s.d. Kini", "Total s.d. Kini",
  "Anggaran Total", "% Anggaran Terpakai", "% Progres Lapangan", "Selisih (poin)", "Status", "Catatan"];

/* ===== Entry point trigger mingguan ===== */
function rekapMingguanOtomatis() {
  var today = isoJakarta_(new Date());
  var end = addDays_(today, -1);        // Minggu kemarin (dijalankan Senin)
  var start = addDays_(end, -6);        // Senin minggu lalu
  var hasil = hitungRekap_(start, end);
  tulisRekap_(hasil, start, end);
  kirimEmail_(hasil, start, end);
}

/** Jalankan manual untuk minggu tertentu, mis. rekapManual("2026-12-01") = minggu yang MULAI tanggal itu (Senin). */
function rekapManual(mulai) {
  var start = mulai || addDays_(isoJakarta_(new Date()), -7);
  var end = addDays_(start, 6);
  var hasil = hitungRekap_(start, end);
  tulisRekap_(hasil, start, end);
  return hasil;
}

/* ===== Inti perhitungan (murni, bisa diuji tanpa Apps Script) ===== */
function hitungRekapDariData_(d, start, end) {
  // d = {anggaran:[{proyek,mat,upah,progres}], nota:[{tgl,proyek,total}], absensi:[...], borongan:[...]}
  var P = {};   // kunci = nama proyek ter-normalisasi
  function get(nama) {
    var k = norm_(nama);
    if (!P[k]) P[k] = { proyek: nama, matMg: 0, upahMg: 0, matAll: 0, upahAll: 0, angMat: 0, angUpah: 0, progres: null, adaAnggaran: false };
    return P[k];
  }
  d.anggaran.forEach(function (a) {
    var p = get(a.proyek);
    p.angMat = a.mat; p.angUpah = a.upah; p.progres = a.progres; p.adaAnggaran = true;
  });
  function tambah(rows, jenis) {
    rows.forEach(function (r) {
      if (!r.proyek || !r.tgl || r.tgl > end) return;       // belanja setelah akhir minggu tidak ikut
      var p = get(r.proyek);
      if (jenis === "mat") { p.matAll += r.total; if (r.tgl >= start) p.matMg += r.total; }
      else { p.upahAll += r.total; if (r.tgl >= start) p.upahMg += r.total; }
    });
  }
  tambah(d.nota, "mat"); tambah(d.absensi, "upah"); tambah(d.borongan, "upah");

  return Object.keys(P).map(function (k) {
    var p = P[k], angTotal = p.angMat + p.angUpah, totAll = p.matAll + p.upahAll;
    var pctAng = angTotal > 0 ? totAll / angTotal * 100 : null;
    var gap = (pctAng !== null && p.progres !== null) ? pctAng - p.progres : null;
    var st, cat = [];
    if (!p.adaAnggaran || angTotal <= 0) { st = "BELUM ADA ANGGARAN"; cat.push("Isi tab Anggaran"); }
    else if (p.progres === null) { st = "PROGRES BELUM DIISI"; cat.push("Isi progres lapangan"); }
    else if (pctAng > 100) { st = "MERAH"; cat.push("Belanja melebihi anggaran"); }
    else if (gap > RK.TOLERANSI_MERAH) { st = "MERAH"; cat.push("Belanja jauh lebih cepat dari progres"); }
    else if (gap > RK.TOLERANSI_KUNING) { st = "KUNING"; cat.push("Belanja mulai lebih cepat dari progres"); }
    else if (gap < -RK.TOLERANSI_MERAH) { st = "CEK DATA"; cat.push("Progres jauh di atas belanja: nota belum masuk atau progres terlalu optimis?"); }
    else st = "HIJAU";
    if (p.angMat > 0 && p.matAll > p.angMat) cat.push("Material melebihi anggaran material");
    if (p.angUpah > 0 && p.upahAll > p.angUpah) cat.push("Upah melebihi anggaran upah");
    return { proyek: p.proyek, matMg: p.matMg, upahMg: p.upahMg, matAll: p.matAll, upahAll: p.upahAll,
      angTotal: angTotal, pctAng: pctAng, progres: p.progres, gap: gap, status: st, catatan: cat.join("; ") };
  }).sort(function (a, b) { return urutStatus_(a.status) - urutStatus_(b.status) || b.pctAng - a.pctAng; });
}
function urutStatus_(s) { return { "MERAH": 0, "KUNING": 1, "CEK DATA": 2, "PROGRES BELUM DIISI": 3, "BELUM ADA ANGGARAN": 4, "HIJAU": 5 }[s]; }

/* ===== Baca sheet ===== */
function hitungRekap_(start, end) {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  function baca(nama) { var sh = ss.getSheetByName(nama); return (sh && sh.getLastRow() > 1) ? sh.getDataRange().getValues().slice(1) : []; }
  var ang = baca(RK.TAB_ANGGARAN).map(function (r) {
    return { proyek: String(r[0] || "").trim(), mat: num_(r[1]), upah: num_(r[2]), progres: r[3] === "" || r[3] === null ? null : num_(r[3]) };
  }).filter(function (a) { return a.proyek; });
  // Nota: B=Tanggal(1) D=Proyek(3) F=Total(5) | Absensi: B=1 C=2 J=Jumlah(9) | Borongan: B=1 C=2 I=Total(8)
  var nota = baca("Nota").map(function (r) { return { tgl: tgl_(r[1]), proyek: String(r[3] || "").trim(), total: num_(r[5]) }; });
  var absn = baca("Absensi").map(function (r) { return { tgl: tgl_(r[1]), proyek: String(r[2] || "").trim(), total: num_(r[9]) }; });
  var borg = baca("Borongan").map(function (r) { return { tgl: tgl_(r[1]), proyek: String(r[2] || "").trim(), total: num_(r[8]) }; });
  return hitungRekapDariData_({ anggaran: ang, nota: nota, absensi: absn, borongan: borg }, start, end);
}

function tulisRekap_(hasil, start, end) {
  var ss = SpreadsheetApp.openById(SHEET_ID), sh = ss.getSheetByName(RK.TAB_REKAP);
  if (!sh) { sh = ss.insertSheet(RK.TAB_REKAP); sh.appendRow(RK_HEADER); sh.setFrozenRows(1); }
  // idempoten: hapus baris minggu yang sama sebelum menulis ulang
  var vals = sh.getDataRange().getValues();
  for (var i = vals.length - 1; i >= 1; i--) { if (tgl_(vals[i][0]) === start) sh.deleteRow(i + 1); }
  var rows = hasil.map(function (h) {
    return [start, end, h.proyek, h.matMg, h.upahMg, h.matMg + h.upahMg, h.matAll, h.upahAll, h.matAll + h.upahAll,
      h.angTotal, h.pctAng === null ? "" : round1_(h.pctAng), h.progres === null ? "" : h.progres,
      h.gap === null ? "" : round1_(h.gap), h.status, h.catatan];
  });
  if (rows.length) sh.getRange(sh.getLastRow() + 1, 1, rows.length, RK_HEADER.length).setValues(rows);
}

function kirimEmail_(hasil, start, end) {
  var to = RK.EMAIL || Session.getEffectiveUser().getEmail();
  var warna = { MERAH: "#c0392b", KUNING: "#d68910", HIJAU: "#1a7f4e" };
  var baris = hasil.map(function (h) {
    return "<tr><td>" + h.proyek + "</td><td align=right>" + rp_(h.matMg) + "</td><td align=right>" + rp_(h.upahMg) +
      "</td><td align=right>" + (h.pctAng === null ? "-" : round1_(h.pctAng) + "%") + "</td><td align=right>" +
      (h.progres === null ? "-" : h.progres + "%") + "</td><td align=right>" + (h.gap === null ? "-" : (h.gap > 0 ? "+" : "") + round1_(h.gap)) +
      "</td><td style='color:" + (warna[h.status] || "#555") + ";font-weight:600'>" + h.status + "</td></tr>";
  }).join("");
  var html = "<div style='font-family:Arial,sans-serif;font-size:13px'><h3>Rekap Mingguan DAG — " + start + " s.d. " + end + "</h3>" +
    "<table border=1 cellpadding=5 cellspacing=0 style='border-collapse:collapse'><tr style='background:#eee'><th>Proyek</th><th>Material minggu ini</th><th>Upah minggu ini</th><th>% anggaran terpakai</th><th>% progres lapangan</th><th>Selisih (poin)</th><th>Status</th></tr>" +
    baris + "</table><p>Selisih = % anggaran terpakai − % progres. Positif besar = uang keluar lebih cepat dari kemajuan fisik. Detail lengkap ada di tab RekapMingguan.</p></div>";
  MailApp.sendEmail({ to: to, subject: "Rekap Mingguan DAG " + start + " s.d. " + end, htmlBody: html });
}

/* ===== Util ===== */
function num_(v) { if (typeof v === "number") return v; var s = String(v == null ? "" : v).replace(/[^\d.-]/g, ""); var n = parseFloat(s); return isNaN(n) ? 0 : n; }
function norm_(s) { return String(s || "").toUpperCase().replace(/\s+/g, " ").trim(); }
function round1_(n) { return Math.round(n * 10) / 10; }
function rp_(n) { return "Rp " + Math.round(n).toLocaleString("en-US"); }
function isoJakarta_(d) { return Utilities.formatDate(d, RK.TZ, "yyyy-MM-dd"); }
function addDays_(iso, n) { var p = iso.split("-"); var d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + n)); return d.toISOString().slice(0, 10); }
function tgl_(v) {
  if (v instanceof Date) return isoJakarta_(v);
  var s = String(v || "").trim(), m;
  if ((m = s.match(/^(\d{4})-(\d{2})-(\d{2})/))) return m[0];
  if ((m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})/))) return m[3] + "-" + ("0" + m[2]).slice(-2) + "-" + ("0" + m[1]).slice(-2);
  return "";
}
