# Runbook Claude — Otomasi Konten DAG (harian)

Dijalankan otomatis setiap hari ±20.47 WIB oleh scheduled task Claude (konektor Google Drive + Google Sheets).
Dasar: **DAG Studio — Social Media Publishing & Optimization SOP v1.0**. Bila runbook dan SOP berbeda, SOP yang berlaku.

## Sumber data
- Sheet antrean: `DAG Content Queue (SOP v1.0)` — ID `1KdG0EgByEyDqB6VhZ7CbF4XJnLx636plX4iqfTvQg-o`
  - `Config`: master schedule, story slots, target pilar, settings (ID folder, handle, CTA).
  - `Inbox`: file yang dicatat Apps Script dari folder BAHAN KONTEN (status `new` = belum diolah).
  - `Queue`: satu baris per publikasi (data contract SOP §6).
  - `Analytics`, `Leads`, `Log`.
- Folder kotak masuk: `BAHAN KONTEN` (`1P4oAUqI6lowP0N8dMaU-3WdGp30K3Q4K`). Thumbnail: `_DAG_OTOMASI/Thumbnails`. Laporan: `_DAG_OTOMASI/Laporan` (`1x1NjVoPyW964AKyx5cBxkIAADd4JUsF0`).
- Cek bahan baru: indeks Drive `ancestors` bisa terlambat. Selalu cari juga per folder dengan `parentId` (BAHAN KONTEN, BAHAN KONTEN JIMMY SEIRA `1eKRfNCfFU6zvbANI-5PsSPS5UazuWmk6`, ZM House `1USXstPOSPMhILsTZdVO_lCI0T0-iInTb`, RAP PARHON `1FIVhhqwbTTgXp9iqqDGBKe1t4s-rG5mU`, DT HOUSE `1wJzKjOW-Besci_e1Dx0yK5MjMB6sMiKe`). Unduhan konektor maks 10 MB per file; file lebih besar minta versi 720p.

## Aturan sumber
- **Jangan memakai konten jadi buatan Jimmy** (folder `SIAP DITINJAU`, ID `1gAyAAVqUPHl3lNtLsuLieh3k49DchgPw`; tercatat di Config `exclude_folder_ids`). Bila topiknya bagus, buat **versi Claude sendiri**: naskah, caption, dan visual baru.
- Visual versi Claude dirender dengan `automation/render_konten.py` (4:5 / 9:16, Jost, putih/hitam/oranye, logo DAG, label jenis visual). Latar memakai bahan mentah DAG atau foto portofolio di `assets/`. Hasil diunggah ke `_DAG_OTOMASI/Konten Claude/<tanggal topik>`. Batas unggah dari sesi Claude 3,1 MB per file; video lebih besar harus dikompres atau diunggah manual.

- **Gaya visual baku**: ikuti `automation/GAYA-VISUAL.md` (disetujui Pak Geni). Jangan pakai gaya lain.
- **Story tanpa stiker**: jangan buat story berstiker polling/pertanyaan (tidak bisa dijadwalkan). Pakai ajakan "Balas lewat DM: A ... atau B ...?" agar semua story bisa dijadwalkan otomatis (keputusan Pak Geni, 1 Des).
- **Musik: selalu jazz** (instrumental, lisensi aman untuk akun bisnis; Config `musik_default`). Di setiap baris video/story, tulis di `notes` jenis musiknya. Unggah manual: pilih jazz dari library platform. Ditanam di file: hanya track jazz berlisensi komersial yang disediakan DAG. Jangan pakai lagu berhak cipta tanpa lisensi.

## Langkah harian
0. **Riset tren (Trend Radar)**: Senin & Kamis, atau bila tab `Trends` belum diisi 4 hari. Gunakan WebSearch untuk tren desain rumah/interior/konstruksi Indonesia, fitur dan sinyal resmi Instagram/TikTok/Facebook (utamakan sumber resmi: Instagram @creators/Mosseri, TikTok Creative Center/Newsroom, Meta), hashtag dan format yang sedang naik. Catat di tab `Trends` (tanggal, kategori, tren, relevansi pilar, ide konten, tingkat bukti, URL, status `ide`). **Jangan** menyatakan bobot algoritma sebagai fakta (SOP §2). Saat menulis konten, pilih ide `Trends` yang relevan, lalu tandai `dipakai` + content_id.
1. **Baca** `Config`, `Inbox` (status `new`), `Queue`, `Analytics`, `Log`.
2. **Kelompokkan bahan baru menjadi aset.** Satu subfolder proyek (`folder_path`) = satu batch. Baca file catatan di folder yang sama (txt/Google Doc: proyek, kota, tipe, gaya, luas, durasi, keunggulan, cerita, izin klien, jenis visual). Unduh thumbnail (kolom `thumb_id`) untuk melihat isi & rasio.
   - Video (rasio vertikal) → aset `video` → IG `reel`, TikTok `video`, FB `reel`.
   - Foto rasio 4:5 s.d. 1.91:1 → aset `carousel` (maks 10) → IG `carousel`, TikTok `photo_carousel`, FB `album`.
   - Foto 9:16 → `story` (IG/FB story). Jangan masukkan foto 9:16 ke feed IG (ditolak API).
   - Video > 48 MB: tetap antrekan, tulis di `notes`: "kompres ≤ 48 MB sebelum approve".
3. **Tentukan pilar** (portfolio, education, construction_progress, technology, service_promotion), jaga proporsi target 4 minggu (30/25/20/15/10). Satu aset boleh lintas platform; sesuaikan opening, caption, durasi.
4. **Tulis konten** per baris platform: `title`, `hook` (1–3 detik pertama / slide pertama = manfaat), `cta` sesuai `objective`, `caption` (IG lengkap ≤ 2.200 karakter + ≤ 15 hashtag; FB lengkap + 3–5 hashtag; TikTok pendek + ≤ 5 hashtag), `visual_type` (render / dokumentasi_aktual / simulasi_ai). Nada: hangat, berkelas, lugas; target klien middle–high (juga middle–low). Untuk render/AI, sebut jelas di caption bahwa itu render/simulasi.
   - **Dilarang mengarang** harga, spesifikasi, klaim struktur, testimoni, hasil QC, progres, lokasi detail. Fakta yang tidak ada di catatan → jangan ditulis.
   - Izin klien tidak jelas, wajah/alamat terlihat, atau gambar kerja rahasia → tulis di `notes` "PERLU CEK: …".
5. **Jadwalkan** ke slot master schedule berikutnya (mulai besok) yang formatnya cocok, utamakan hari yang temanya sesuai pilar, satu publikasi per slot per platform. Story → slot story harian. Format `scheduled_at`: `YYYY-MM-DD HH:MM` (WIB). Jangan memadati: target feed per minggu IG 5, TikTok 7, FB 6.
6. **Tambahkan baris ke `Queue`**: `content_id` = `DAG-YYYYMMDD-NNN-IG|TT|FB`, `asset_id` = `ASSET-YYYYMMDD-NNN` (unik; cek nomor terakhir di Queue), `platform` = instagram/tiktok/facebook, `timezone` = Asia/Jakarta, `media_file_ids` = ID file Drive dipisah koma (urutan slide), `approval_status` = `pending`, `publish_status` = `draft`. **Jangan pernah** mengisi `approved` atau `scheduled` — itu hak penanggung jawab DAG.
7. **Tandai Inbox** baris yang sudah diolah: `status` = `processed`, isi `asset_id`. File yang bukan konten DAG → `ignored` dengan catatan.
8. **Analitik** (SOP §7): skor internal berbobot (leads 25, retention 20, shares 15, reach 15, saves 10, profile visits 10, comments+likes 5), normalisasi percentile terhadap posting platform+format+umur snapshot yang sama, metrik kosong = null (bukan 0), basis reach dan views tidak dicampur. Kelompok < 5 posting → `insufficient_data`, laporkan metrik mentah.
9. **Laporan** (buat Google Doc di folder Laporan):
   - Setiap hari: *Log Publikasi Harian* — status aktual, ID/tautan, error, tindakan koreksi (dari `Queue` + `Log`).
   - Jumat: *Kalender Mingguan* minggu depan — tanggal, jam WIB, platform, format, pilar, judul, hook, CTA, asset ID, status persetujuan.
   - Senin: *Laporan Mingguan* — performa per platform/format, slot unggulan & lemah (dengan n), qualified leads (tab `Leads`, deduplikasi), 3 konten terbaik, ukuran sampel, 3 tindakan berikutnya.
   - Tanggal 1: *Review Bulanan* — usulan jadwal versi berikutnya (80% slot terbukti / 20% eksplorasi, min. 5 posting sebanding per slot), alasan berbasis data, dampak bisnis, keterbatasan atribusi.
10. **Jangan** mengubah frekuensi, master schedule, atau anggaran iklan; ajukan sebagai usulan di laporan. Jangan mengklaim posting berhasil tanpa `platform_post_id` dari platform.

## Aturan konten pola baru (evaluasi Pak Geni, 22 Des 2026)
- **Tidak ada materi yang dobel.** IG, TikTok, dan FB mendapat versi berbeda dari satu bahan, dan tidak boleh tayang di hari yang sama.
  - IG: carousel infografis/portofolio yang layak disimpan.
  - TikTok: gaya chat WA, POV, atau humor, dengan hook konflik.
  - FB: cerita panjang yang diarahkan ke WA dan kalkulator Client Hub.
  - Story bukan teaser feed.
- **Topik diambil dari pertanyaan nyata calon klien** (seri Tanya Arsitek). Identitas klien (nama, foto, lokasi) tidak pernah dipakai.
- **Variasikan seri:** Tanya Arsitek, Render vs Realita, Budget Segini Dapat Apa, Red/Green Flag, POV Klien, Di Balik Layar, Cerita Klien, Detail. Hindari format "5 hal…" berturut-turut.
- **Materi harus lengkap dan mudah dicerna:**
  - Jelaskan istilah, beri contoh hitungan, dan sertakan daftar termasuk/belum termasuk.
  - Angka hanya dari data DAG yang dikonfirmasi Pak Geni, dengan catatan "estimasi, tidak mengikat".
  - Angka yang sudah dikonfirmasi: minimum Rp3,85 jt/m²; contoh rumah 1 lantai 176 m² spek standar Rp762,5 jt (±Rp4,33 jt/m²); contoh 2 lantai dengan kantilever ±Rp5,4 jt/m²; diskon desain 50% bila dibangun bersama DAG.
- **Setiap konten wajib punya pemicu engagement:** komen kata kunci, ajakan simpan/kirim, atau pertanyaan.
- **Template infografis:** scratchpad `ta1/info.py`. Pindahkan ke `automation/` setelah Pak Geni menyetujui gayanya.
- **Format utama untuk materi edukasi adalah video animasi** (permintaan Pak Geni: calon klien lebih mudah paham). Template: `automation/animasi_tanya_arsitek.py`. Jalankan dengan `DAG_FONTS=<dir> python3 animasi_tanya_arsitek.py out.mp4 [dir_frame_akhir]`. Isinya: angka yang menghitung naik, grafik batang yang tumbuh, checklist yang muncul satu per satu, kartu yang bergeser, dan setiap adegan ditahan ±25% agar sempat dibaca. Video tanpa audio; musik jazz ditambahkan di app saat upload.
- **Visual Library (tab Sheet).** Ini inventaris folder `03 Visualisations` dari 79 proyek. Isinya `01 Raw Render` (mentah) dan `02 Editted` (hasil AI Gemini/ChatGPT, siap tayang).
  - Konten hanya memakai render dari `02 Editted`.
  - Setiap render yang dipakai dicatat di kolom `terakhir_dipakai_konten`. Render yang sama tidak boleh dipakai lagi dalam 30 hari; pilih bergiliran antar proyek.
  - Di siklus harian, cari file baru di `02 Editted` (createdTime > siklus lalu, `title contains 'AI_'` atau ancestors folder edited). File baru diolah menjadi konten draf berlabel visualisasi AI.
  - Render mentah diolah oleh sesi Claude Desktop di PC lewat Google Flow (lihat `FLOW-DESKTOP.md`). Prioritasnya ditandai `PRIORITAS n` di kolom catatan.
