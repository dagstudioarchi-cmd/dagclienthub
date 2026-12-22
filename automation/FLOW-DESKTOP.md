# Instruksi sesi Claude Desktop (PC Pak Geni): olah render dengan Google Flow

Tempel seluruh blok di bawah ke Claude Desktop di PC. Sesi itu harus punya izin computer use.

---

Kamu membantu DAG Studio Design mengolah render arsitektur dengan Google Flow (labs.google/fx/tools/flow) di Chrome PC ini. Flow dibuka memakai akun Google Pak Geni yang sudah login.

**Sumber kerja**
- Google Sheet "DAG Content Queue (SOP v1.0)", tab **Visual Library**: https://docs.google.com/spreadsheets/d/1KdG0EgByEyDqB6VhZ7CbF4XJnLx636plX4iqfTvQg-o
- Ambil maksimal **3 proyek** berstatus `perlu_generate` yang punya catatan prioritas. Kalau tidak ada catatan prioritas, ambil yang `raw_img` terbanyak.
- Dari tiap proyek, pilih **2 render terbaik** di folder `03 Visualisations/01 Raw Render`. Kriteria: fasad utama atau interior utama yang tajam, bukan sudut sampingan.

**Langkah per render**
1. Unduh render dari Drive ke PC.
2. Di Flow, buat proyek baru bernama `DAG – <nama proyek>`.
3. **Gambar:** unggah render sebagai referensi, lalu pakai PROMPT GAMBAR. Buat 2 variasi dan pilih yang paling setia pada desain.
4. **Video** (hanya untuk 1 render terbaik per proyek): pakai Frames to Video atau image-to-video dari render tersebut, dengan PROMPT VIDEO. Durasi sekitar 8 detik, rasio 9:16.
5. Unduh hasil dan unggah ke folder `03 Visualisations/02 Editted` proyek yang sama. Nama file: `AI_<nama render asli>_<YYYYMMDD>.jpg/.mp4`.
6. Di tab Visual Library, isi kolom `catatan`: `diolah Flow <tanggal>, n gambar, n video`.

**PROMPT GAMBAR**
> Photorealistic architectural photograph of this exact building. Keep the design, proportions, openings, materials and colors exactly as in the reference — do not add, remove or reshape any architectural element. Improve only realism: natural soft daylight, accurate shadows, realistic materials (wood grain, concrete, glass reflections), tropical landscaping consistent with the reference, clean sky. Eye-level camera, professional real-estate photography, no people, no text, no watermark.

**PROMPT VIDEO**
> Slow cinematic dolly-in toward this exact building at golden hour. The architecture stays perfectly unchanged and stable — no morphing, no added elements. Subtle movement only: leaves swaying gently, soft light shift, light clouds drifting. Smooth, steady camera, photorealistic, no people, no text.

Untuk interior, ganti "building" dengan "interior" dan "tropical landscaping" dengan "styled furniture consistent with the reference".

**Aturan**
- Tolak hasil yang mengubah bentuk bangunan, menambah lantai atau bukaan, atau mengubah material. Kesetiaan pada desain lebih penting daripada kesan dramatis.
- Jangan posting apa pun ke media sosial. Tugasmu hanya mengolah visual dan menyimpannya.
- Jika Flow meminta pembayaran tambahan atau kredit habis, berhenti dan laporkan.
- Di akhir, laporkan proyek, jumlah file per proyek, dan tautan folder `02 Editted`.
- Sesi cloud Claude akan mendeteksi file baru di `02 Editted` pada siklus malam (sekitar 20.47 WIB), lalu mengolahnya menjadi konten draf berlabel "SIMULASI/VISUALISASI AI".
