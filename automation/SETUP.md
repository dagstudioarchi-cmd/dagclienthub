# Setup Otomasi Konten DAG (±30 menit, sekali saja)

## Gambaran
```
Upload ke Drive "BAHAN KONTEN"  ─►  Apps Script mencatat file + thumbnail (tiap 30 mnt)
                                        │
                                        ▼
Claude (tiap hari 20.47 WIB) menulis hook, caption per platform, pilar, slot jadwal SOP
→ baris baru di Sheet "DAG Content Queue" dengan approval_status = pending
                                        │
             Bapak cek & ubah approval_status → approved   (satu-satunya langkah manual)
                                        │
                                        ▼
Apps Script memposting tepat waktu ke Instagram & Facebook (Meta Graph API resmi, cek tiap 5 mnt)
TikTok → email pengingat + antrean manual (API TikTok butuh audit aplikasi)
                                        │
                                        ▼
Insight 24 jam / 72 jam / 7 hari → tab Analytics → laporan mingguan & bulanan dari Claude
```

## Cara upload bahan
Buat **satu subfolder per proyek/batch** di `BAHAN KONTEN`, misalnya `Rumah Bekasi - Finishing`. Isi dengan:
- Foto: rasio 4:5 (1080×1350) untuk feed, 9:16 untuk story. Video: vertikal 9:16, maksimal 48 MB, sudah diedit.
- File `info` (Google Doc atau .txt) berisi: proyek, kota, tipe, gaya, luas, durasi, keunggulan, cerita, **izin klien (ya/tidak)**, **jenis visual (render / dokumentasi aktual / simulasi AI)**.

Tanpa file info, Claude tetap membuat caption, tapi tanpa angka atau fakta (SOP melarang mengarang).

## Langkah 1: siapkan akun Meta
1. Instagram DAG harus **akun Profesional (Bisnis)** dan **terhubung ke Halaman Facebook** DAG.
2. Di **business.facebook.com**, masukkan Halaman dan akun Instagram ke portofolio bisnis DAG.
3. Di **developers.facebook.com**: *Create App* → tipe **Business** → hubungkan ke portofolio bisnis DAG.
4. Di **Business Settings → Users → System users**:
   - Tambah *system user* (Admin).
   - *Assign assets*: Halaman (full control), akun Instagram, dan aplikasi tadi.
   - *Generate new token* → pilih aplikasi → masa berlaku **Never** → centang izin berikut:
     `pages_show_list, pages_read_engagement, pages_manage_posts, instagram_basic, instagram_content_publish, instagram_manage_insights, read_insights, business_management`
   - Simpan token. **Jangan kirim token lewat chat.**
5. Cari ID di **Graph API Explorer** (developers.facebook.com/tools/explorer) memakai token tadi:
   - `me/accounts` → `id` Halaman = **PAGE_ID**
   - `{PAGE_ID}?fields=instagram_business_account` → **IG_USER_ID**

## Langkah 2: pasang Apps Script di Sheet
1. Buka Sheet **DAG Content Queue (SOP v1.0)**, lalu klik **Ekstensi → Apps Script**.
2. Hapus isi `Code.gs`, lalu tempel seluruh isi file `DAG-Publisher-Code.gs` (ada di folder `_DAG_OTOMASI`). Simpan.
3. Buka ⚙ **Project Settings → Script properties** dan tambahkan:

   | Property | Isi |
   |---|---|
   | `META_TOKEN` | token System User |
   | `PAGE_ID` | ID Halaman FB |
   | `IG_USER_ID` | ID Instagram Bisnis |
   | `DRY_RUN` | `true` |

4. Muat ulang Sheet. Menu **DAG Otomasi** akan muncul.
   - Pilih **1. Pasang pemicu otomatis**, lalu izinkan akses (Google akan memperingatkan "unverified app" karena ini script milik Bapak sendiri; pilih *Advanced → Go to …*).
   - Pilih **2. Tes koneksi Meta**. Nama Halaman dan @Instagram harus muncul.

## Langkah 3: uji lalu aktifkan
1. Selama 1–2 hari biarkan `DRY_RUN = true`. Setujui 1–2 baris, lalu cek tab **Log**. Baris `dry_run ok` berarti file dan jadwal valid; tidak ada yang dikirim ke Meta.
2. Jika sudah yakin, ubah `DRY_RUN` menjadi `false`. Mulai saat itu konten yang **approved** akan tayang otomatis sesuai `scheduled_at`.
3. Error akan dikirim ke email dan dicatat di kolom `error` dan `corrective_action`.

## Menyetujui konten (rutin harian)
- Buka tab **Queue**, filter `approval_status = pending`.
- Baca hook, caption, `notes` (terutama baris "PERLU CEK"), dan buka media lewat ID-nya.
- Ubah status menjadi **approved**, atau **rejected** atau perbaiki teksnya dulu. Jadwal bisa digeser lewat `scheduled_at` (format `YYYY-MM-DD HH:MM`).
- Setelah approved, `publish_status` otomatis berubah menjadi `scheduled` (atau `manual_queue` untuk TikTok).

## Batasan yang perlu diketahui
- Batas ukuran file 48 MB per foto/video (batas Apps Script).
- Carousel IG dan album FB otomatis hanya untuk **foto**. Video selalu sebagai Reels.
- Foto 9:16 tidak bisa masuk feed IG lewat API, hanya story.
- Nama metrik insight Meta sering berubah. Metrik yang tidak tersedia dibiarkan kosong (null), sesuai SOP.
- TikTok masih manual sampai aplikasi lolos audit TikTok Content Posting API.
- Edit video (potong, musik, teks) belum otomatis. Upload master yang sudah diedit, atau pakai Content Studio / CapCut.
