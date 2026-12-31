"""Kalender & produksi konten DAG Studio — Januari 2027.

Jalankan:  DAG_FONTS=<dir font> python3 jan2027_konten.py <dir render> <dir output> [build|rows] [filter]
- build : render semua aset (carousel/story jpg, reel mp4) ke <dir output>/<ASSET-ID>/
- rows  : cetak baris Queue (JSON) — status selalu 'pending', tidak pernah approved/scheduled.

Aturan yang dijaga di sini:
- satu aset tidak tayang di 2 platform pada hari yang sama; caption tiap platform berbeda;
- angka harga hanya angka DAG yang sudah dikonfirmasi + label "estimasi, tidak mengikat";
- render hanya dari folder 02 Editted, satu render tidak dipakai di dua aset bulan ini
  (kecuali latar blur di reel edukasi & story teaser yang mempromosikan reel minggu yang sama);
- tanpa identitas klien (nama pemilik, alamat detail, angka RAB klien); nomor rumah di render diblur.
"""
import json
import sys
from pathlib import Path

DISC = '*Angka adalah estimasi DAG Desember 2026, tidak mengikat. Harga final mengikuti desain final & RAB.'
CH = 'dagstudioarchi-cmd.github.io/dagclienthub'
WA = '0852 2089 0007'
AI = 'Visual: render/visualisasi AI dari desain DAG Studio.'
JAZZ = '🎵 Musik: jazz (pilih dari library musik IG/TikTok saat upload)'


def ig_tags(*t):
    return ' '.join(list(t) + ['#DAGStudioDesign', '#dagdesign'])


A = []  # daftar aset


def asset(**k):
    A.append(k)
    return k


# ============================================================ MINGGU 1 (1–3 Jan)
asset(id='ASSET-20270101-001', kind='chat', pillar='education', name='TT chat: Resolusi 2027 mulai bangun rumah',
      hook='Chat pertama di WA kami tahun ini', cta='Komen MULAI', label='grafis teks (chat)',
      slides=[
          dict(t='chat', top='Chat pertama yang masuk tahun ini', msgs=[('k', 'Kak, tahun ini pengen mulai bangun rumah. Mulainya dari mana ya?'), ('a', 'Mulai dari 3 hal dulu: daftar ruang yang dibutuhkan, angka budget kasar, dan ukuran lahan.')]),
          dict(t='chat', msgs=[('k', 'Budget 500 juta cukup buat apa kak?'), ('a', 'Estimasi kami: rumah 1 lantai spek standar sekitar 115 m². Kalau 2 lantai dengan banyak bagian melayang sekitar 93 m².'), ('a', 'Itu estimasi Des 2026 ya, tidak mengikat. Belum termasuk tanah.')]),
          dict(t='chat', msgs=[('k', 'Desainnya bayar lagi?'), ('a', 'Biaya desain dihitung terpisah. Kalau dibangun bersama DAG, desainnya diskon 50%.'), ('k', 'Oke kak, aku siapin ukuran lahannya dulu!')]),
          dict(t='chat', msgs=[('a', 'Siap. Kirim ukuran lahan + daftar ruang, nanti kami bantu hitung estimasinya.')], bottom='Komen MULAI kalau 2027 kamu juga mau mulai bangun rumah.'),
      ],
      tt='Resolusi 2027: punya rumah sendiri 🏡 Ini chat pertama yang masuk ke WA kami tahun ini, slide 2 ada hitungan budget-nya.\nKomen MULAI kalau kamu juga mau mulai tahun ini 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#bangunrumah #rumah2027 #biayabangunrumah #arsitek #tanyaarsitek',
      slots=[('tiktok', 'photo_carousel', '2027-01-01 17:00', 'discovery')])

asset(id='ASSET-20270101-002', kind='story', pillar='engagement', name='Story Tahun Baru: bangun atau renovasi?',
      hook='2027 kamu mau bangun baru atau renovasi?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='2027 kamu lebih ke mana?', opts=[('A', 'zm_fasad_depan.jpg', 'Bangun rumah baru'), ('B', 'ima_teras.png', 'Renovasi rumah lama')]),
              dict(t='cta', title='Apa pun pilihanmu, mulai dari desain.', body='Kirim ukuran lahan & daftar ruang. Kami bantu hitung estimasinya.', dm='Balas DM: MULAI')],
      ig='Story (2 frame). Frame 1: balas lewat DM A atau B. Frame 2: ajakan DM MULAI.',
      slots=[('instagram', 'story', '2027-01-01 12:00', 'engagement')])

asset(id='ASSET-20261225-001', kind='existing', pillar='education', name='Tahun Baru — 4 langkah sebelum bangun/renovasi (Queue row 60)',
      media='12yQcDQpcT8vU-p5DdL5Czc6qxdJ3axgx,1XRGxpDLZUiDFLtb7HDUvW65hyWy55RsZ,1pztfT1QSkqDJSAnRP368zzgAicwKbKRG,19mwDUXd9zSejcNkde-FUGAi1i_itrq_e,1cnNFPszD6mE_O5Q3v-jcKV2cND-LiNfJ,1NZ_DN0fgRbSx_D0BQ3pOHxpy7SzpbNOs',
      hook='4 hal yang perlu disiapkan sebelum bangun di 2027', cta='Komen nomor langkah', label='visualisasi AI (dari render DAG) + teks',
      tt='4 hal yang wajib kamu siapkan sebelum bangun/renovasi di 2027 ✅\nKamu sudah di langkah nomor berapa? Komen 1–4 👇\n🎵 jazz\n#bangunrumah #renovasirumah #rumah2027 #tipsbangunrumah #arsitek',
      fb='Awal tahun biasanya jadi waktu banyak keluarga mulai serius merencanakan rumah. Supaya rencana itu tidak berhenti di angan-angan, ada 4 langkah sederhana yang bisa dimulai minggu ini:\n\n1. Tulis kebutuhan ruang: berapa kamar, perlu ruang kerja, gudang, atau carport untuk berapa mobil.\n2. Pegang angka budget kasar. Sebagai acuan, estimasi minimum bangun DAG mulai Rp3,85 juta/m².\n3. Ukur dan kenali lahan: lebar depan, arah matahari, akses jalan.\n4. Lihat rumahnya dulu lewat desain 3D sebelum satu bata pun dipasang.\n\nLangkah mana yang paling sulit untuk Anda? Tulis di komentar, tim kami bantu jawab.\n\nKonsultasi gratis tanpa ikatan: WhatsApp ' + WA + '\nKalkulator estimasi online: ' + CH + '\n\n' + DISC + '\n#BangunRumah #RenovasiRumah #RencanaRumah2027 #DAGStudioDesign',
      slots=[('tiktok', 'photo_carousel', '2027-01-02 09:00', 'discovery'), ('facebook', 'album', '2027-01-03 09:00', 'consideration')])

asset(id='ASSET-20261227-001', kind='existing', pillar='portfolio', name='Showcase YP House (Queue row 61/62) — versi FB',
      media='1w5va2Acp4W0mCw1fiGacp6Uj1exli4bc', hook='Rumah di gang kecil, tapi terasa lapang', cta='WA', label='render (Flow); aktifkan label AI',
      fb='Lahan tidak luas bukan alasan rumah terasa sempit.\n\nYP House berdiri di sebuah gang kecil di Tasikmalaya. Fasad kayu yang hangat, taman tropis tepat di depan teras, ruang keluarga yang terbuka ke dapur, dan kamar tidur yang tenang dengan panel kayu walnut. Semua dirancang supaya setiap sudutnya terasa lapang dan nyaman ditinggali.\n\nBagian mana yang paling Anda suka? Tulis di komentar.\n\nDesain oleh DAG Studio. Konsultasi desain & bangun: WhatsApp ' + WA + '\n' + AI + '\n#DesainRumah #RumahTropis #RumahMinimalis #DAGStudioDesign',
      slots=[('facebook', 'reel', '2027-01-01 10:00', 'awareness')])

asset(id='ASSET-20270103-001', kind='story', pillar='engagement', name='Story: 1 lantai atau 2 lantai?',
      hook='Rumah impianmu 1 lantai atau 2 lantai?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='Rumah impianmu yang mana?', opts=[('A', 'gege_fasad.png', '1 lantai'), ('B', 'ima_depan.png', '2 lantai')]),
              dict(t='photo', img='zm_aerial2.jpg', kicker='Minggu depan di @dag.design', title='Budget segini, dapat rumah seluas apa?', body='Hitungan jujur Rp300 jt, Rp500 jt, Rp800 jt. Nyalakan notifikasi.', dm='Balas DM: HITUNG')],
      ig='Story 2 frame (IG & FB): polling via DM + teaser carousel Budget.',
      slots=[('instagram', 'story', '2027-01-03 19:00', 'engagement'), ('facebook', 'story', '2027-01-03 18:00', 'engagement')])

# ============================================================ MINGGU 2 (4–10 Jan)
asset(id='ASSET-20261222-001', kind='existing', pillar='education', name='Tanya Arsitek #1 — harga per m² termasuk apa (row 54/55/56)',
      media='1UQq4Kl72zIaaCgzQQU7Ydrw2ebX2HmGq,1IGdzK8St4A3MyVu1rx-vDi5dkyArbimT,16qcHYpk9fMH9cywsE9rk-kYyEXCSiwqa,1qASf2jkkV26PkRa4I2yTmRIHBmMH1BBJ,1-_v1AmftsqJVTuIaD4jo61hAioMEYGQw,1bm6nbP2_9xwvSJUIvKf1O_dH3wPfTG1P,1CooUooKx1MElcrv0Fr1EPnN0VrrxM1Nn,1pR1xxR3IVPMTgPynJ1pIWD-Wsfu3_N1x,1Mtqc2dZ5ocdVnHIvO9dlFeVktkmwGavm',
      hook='Harga per m² itu sudah termasuk apa saja?', cta='Komen RINCIAN', label='render (cover) + infografis',
      reschedule={54: '2027-01-04 14:00', 55: '2027-01-04 17:00', 56: '2027-01-08 10:00'},
      tt='Harga bangun per m² itu udah termasuk apa aja sih? 🤔 Geser, kami bongkar contoh hitungan asli rumah 176 m².\nKomen RINCIAN kalau mau tanya lebih lanjut 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#biayabangunrumah #rabrumah #bangunrumah #tanyaarsitek #arsitek',
      slots=[('tiktok', 'photo_carousel', '2027-01-06 17:00', 'consideration')])

asset(id='ASSET-20261222-002', kind='existing', pillar='education', name='Tanya Arsitek #1 animasi (row 57)',
      media='1MPZ64xCmZQzeoQ6erTLelj-C0pMCUtU7', hook='Harga per meter sudah termasuk apa?', cta='Komen RINCIAN', label='animasi infografis + render',
      reschedule={57: '2027-01-07 19:00'},
      tt='1 menit paham harga bangun rumah per m² ⏱️ dari rincian biaya sampai kenapa harganya bisa beda.\nSimpan & kirim ke pasangan 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#biayabangunrumah #bangunrumah #tanyaarsitek #rabrumah #arsitek',
      fb='Berapa sebenarnya biaya bangun rumah per meter persegi, dan angka itu sudah termasuk apa saja?\n\nDalam video 1 menit ini kami jelaskan dengan contoh hitungan asli rumah 1 lantai 176 m²: rincian per tahap pekerjaan, apa yang sudah dan belum termasuk, serta kenapa harga per m² bisa berbeda antara rumah 1 lantai dan 2 lantai.\n\nSemoga membantu Anda menyusun rencana dengan lebih tenang. Ada pertanyaan? Tulis di komentar.\n\nEstimasi rumah Anda: WhatsApp ' + WA + ' atau kalkulator ' + CH + '\n' + DISC + '\n#BiayaBangunRumah #TanyaArsitek #BangunRumah #DAGStudioDesign',
      slots=[('tiktok', 'video', '2027-01-05 16:00', 'discovery'), ('facebook', 'reel', '2027-01-09 09:00', 'consideration')])

asset(id='ASSET-20270105-001', kind='showcase', pillar='portfolio', name='Reel HSN House — 5 opsi fasad, kamu pilih nomor berapa?',
      project='HSN House', hook='Satu rumah. Lima pilihan wajah.', hook_sub='Kamu pilih nomor berapa?', label='render/visualisasi AI dari desain DAG',
      scenes=[('hsn_opsi1.png', 'Opsi 1', 'in', .5), ('hsn_opsi2.png', 'Opsi 2', 'out', .5), ('hsn_opsi3.png', 'Opsi 3', 'pan_r', .5),
              ('hsn_opsi4.png', 'Opsi 4', 'in', .5), ('hsn_opsi6.png', 'Opsi 5', 'out', .5), ('hsn_dapur.jpg', 'Dapur', 'pan_l', .5), ('hsn_ruang_atas.jpg', 'Ruang Keluarga', 'in', .5)],
      hookline='Satu rumah. Lima pilihan wajah.', cta='Komen nomor 1–5',
      ig='Satu rumah. Lima pilihan wajah. 😊\n\nHSN House punya karakter yang tidak biasa: dua jendela bulat dan bukaan lengkung yang membuat fasadnya seperti sedang tersenyum. Sebelum desain dikunci, kami menyiapkan beberapa opsi material dan warna supaya pemilik bisa melihat langsung bedanya: putih bersih, beton ekspos, sampai batu alam yang hangat saat lampu menyala.\n\nDi dalam, dapur dengan island marmer, kabinet kayu, dan lampu LED tersembunyi menyambung ke ruang keluarga yang terang.\n\nKalau ini rumahmu, kamu pilih opsi nomor berapa? Tulis 1–5 di komentar 👇\n\nMau rumah dengan karakter sendiri? Konsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#FasadRumah', '#DesainFasad', '#RumahUnik', '#RumahMinimalis', '#DesainRumah', '#ArsitekTasikmalaya', '#RumahModern', '#InteriorDesign', '#KitchenIsland', '#ArsitekturIndonesia'),
      tt='Satu rumah, lima wajah 😊 kamu pilih nomor berapa? Komen 1–5 👇\nVisualisasi dari desain DAG Studio.\n🎵 jazz\n#fasadrumah #desainrumah #rumahunik #arsitek #dagdesign',
      fb='Satu rumah, lima pilihan wajah.\n\nSebelum desain HSN House dikunci, kami menyiapkan beberapa opsi fasad: putih bersih, beton ekspos, sampai batu alam yang terlihat hangat saat lampu menyala. Dengan begitu pemilik bisa membandingkan langsung, bukan menebak-nebak dari gambar dua dimensi.\n\nKalau ini rumah Anda, pilih opsi nomor berapa? Tulis di komentar.\n\nKonsultasi desain gratis tanpa ikatan: WhatsApp ' + WA + '\n' + AI + '\n#FasadRumah #DesainRumah #RumahModern #DAGStudioDesign',
      slots=[('instagram', 'reel', '2027-01-05 19:00', 'engagement'), ('facebook', 'reel', '2027-01-07 09:00', 'engagement'), ('tiktok', 'video', '2027-01-09 09:00', 'discovery')])

asset(id='ASSET-20270104-001', kind='carousel', pillar='education', name='Tanya Arsitek #2 — Budget segini dapat rumah seluas apa?',
      hook='Budget segini, dapat rumah seluas apa?', cta='Komen HITUNG / WA', label='render (cover) + infografis',
      slides=[
          dict(t='cover', img='zm_aerial_sawah.png', kicker='Tanya Arsitek #2', title='Budget Segini, Dapat Rumah Seluas Apa?', sub='Rp300 jt, Rp500 jt, Rp800 jt. Hitungan jujur dari arsitek.', series='Edukasi'),
          dict(t='text', num='01', title='Rumusnya sederhana', body='Perkiraan luas bangunan = budget dibagi harga bangun per m².\n\nHarga per m² dipengaruhi jumlah lantai, bentuk bangunan, dan spesifikasi material.', note='Semua angka di sini estimasi DAG Desember 2026, tidak mengikat. Belum termasuk harga tanah.'),
          dict(t='table', kicker='Rumah 1 lantai, spek standar', title='± Rp4,33 juta per m²', head=('Budget bangun', 'Perkiraan luas'), rows=[('Rp300 juta', '± 69 m²', False, 'contoh: 2 kamar + ruang keluarga'), ('Rp500 juta', '± 115 m²', False, 'contoh: 3 kamar + carport'), ('Rp800 juta', '± 185 m²', True, 'contoh: 4 kamar + ruang kerja')], note='Acuan dari contoh hitungan asli DAG: rumah 1 lantai 176 m² = Rp762,5 juta.'),
          dict(t='table', kicker='Rumah 2 lantai, banyak bagian melayang', title='± Rp5,4 juta per m²', head=('Budget bangun', 'Perkiraan luas'), rows=[('Rp300 juta', '± 55 m²'), ('Rp500 juta', '± 93 m²'), ('Rp800 juta', '± 148 m²', True)], note='Lebih mahal per m² karena struktur lebih berat: kolom, balok, plat lantai, dan tangga.'),
          dict(t='text', num='02', title='Mau lebih hemat?', bullets=['Spek bisa diturunkan, minimum sekitar Rp3,85 juta/m².', 'Bentuk bangunan sederhana lebih efisien daripada banyak bagian melayang.', 'Bangun bertahap: struktur siap untuk lantai 2, finishing menyusul.']),
          dict(t='text', num='03', title='Sudah termasuk apa?', bullets=['Sudah: kitchen set, plafon, finishing lantai, cat dinding standar.', 'Belum: biaya desain (diskon 50% bila dibangun bersama DAG), variasi dinding panel kayu/batu, upgrade material, harga tanah.']),
          dict(t='cta', title='Mau hitungan untuk lahanmu?', body='Kirim ukuran lahan & daftar ruang. Kami bantu estimasi, gratis tanpa ikatan.', disclaimer='*Estimasi Des 2026, tidak mengikat. Angka final dari RAB setelah desain.'),
      ],
      ig='Budget segini, dapat rumah seluas apa? 🏡\n\nPertanyaan ini hampir setiap hari masuk ke WA kami. Jadi kami hitungkan dengan angka estimasi DAG yang sebenarnya:\n\n🏠 Rumah 1 lantai, spek standar (± Rp4,33 jt/m²)\nRp300 jt ≈ 69 m² · Rp500 jt ≈ 115 m² · Rp800 jt ≈ 185 m²\n\n🏢 Rumah 2 lantai, banyak bagian melayang (± Rp5,4 jt/m²)\nRp300 jt ≈ 55 m² · Rp500 jt ≈ 93 m² · Rp800 jt ≈ 148 m²\n\nKenapa 2 lantai lebih mahal per m²? Karena strukturnya lebih berat: kolom, balok, plat lantai, dan tangga.\n\nSudah termasuk kitchen set, plafon, finishing lantai, dan cat standar. Belum termasuk harga tanah, biaya desain (diskon 50% bila dibangun bersama DAG), dan upgrade material.\n\nSimpan post ini, lalu tulis di komentar: budget kamu di kisaran berapa? Kami bantu kira-kira luasnya.\n\nHitung lebih detail: WA ' + WA + ' atau kalkulator ' + CH + '\n\n' + DISC + '\n' + ig_tags('#TanyaArsitek', '#BiayaBangunRumah', '#BudgetRumah', '#RABRumah', '#BangunRumah', '#RumahMinimalis', '#ArsitekTasikmalaya', '#TipsBangunRumah', '#Rumah2Lantai'),
      tt='Budget 300, 500, 800 juta dapat rumah seluas apa? 🏡 Hitungan jujur dari arsitek, slide 4 bikin kaget.\nKomen budget kamu, kami bantu kira-kira 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#biayabangunrumah #budgetrumah #bangunrumah #tanyaarsitek #arsitek',
      fb='"Kak, budget saya sekian, kira-kira bisa dapat rumah seluas apa?"\n\nPertanyaan ini sangat sering kami terima. Jawabannya bergantung pada jumlah lantai dan spesifikasi. Berikut estimasi DAG yang bisa dijadikan pegangan awal:\n\nRumah 1 lantai, spesifikasi standar (± Rp4,33 juta/m²):\n• Rp300 juta ≈ 69 m²\n• Rp500 juta ≈ 115 m²\n• Rp800 juta ≈ 185 m²\n\nRumah 2 lantai dengan banyak bagian melayang (± Rp5,4 juta/m²):\n• Rp300 juta ≈ 55 m²\n• Rp500 juta ≈ 93 m²\n• Rp800 juta ≈ 148 m²\n\nRumah 2 lantai lebih mahal per m² karena strukturnya lebih berat. Bila ingin lebih hemat, spesifikasi bisa disesuaikan (minimum sekitar Rp3,85 juta/m²), bentuk bangunan dibuat lebih sederhana, atau pembangunan dilakukan bertahap.\n\nSudah termasuk kitchen set, plafon, finishing lantai, dan cat standar. Belum termasuk harga tanah, biaya desain (diskon 50% bila dibangun bersama DAG), dan upgrade material.\n\nIngin estimasi untuk lahan Anda? Kirim ukuran lahan dan daftar ruang ke WhatsApp ' + WA + ', atau coba kalkulator ' + CH + '\n\n' + DISC + '\n#BiayaBangunRumah #BudgetRumah #TanyaArsitek #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-04 09:00', 'consideration'), ('instagram', 'carousel', '2027-01-06 12:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-10 09:00', 'discovery')])

asset(id='ASSET-20270105-002', kind='showcase', pillar='portfolio', name='Reel ZM House — eksterior',
      project='ZM House', hook='Rumah yang dikelilingi hijau,', hook_sub='dirancang supaya angin dan cahaya ikut tinggal.', label='render/visualisasi AI dari desain DAG',
      scenes=[('zm_aerial2.jpg', 'Tampak Atas', 'in', .5), ('zm_fasad_tabebuya.jpg', 'Fasad', 'pan_r', .5), ('zm_fasad_depan.jpg', 'Fasad Depan', 'out', .5),
              ('zm_fasad_samping.jpg', 'Sisi Samping', 'pan_l', .5), ('zm_carport.jpg', 'Carport', 'in', .5), ('zm_rooftop.jpg', 'Rooftop', 'out', .5)],
      cta='WA / komen ZM',
      ig='Rumah yang dikelilingi hijau, dirancang supaya angin dan cahaya ikut tinggal. 🌿\n\nZM House kami rancang dengan atap lebar yang meneduhkan, bukaan besar ke arah taman, dan rooftop untuk menikmati sore. Dari carport sampai sisi samping, setiap bidang dipikirkan supaya rumah tetap sejuk di iklim tropis tanpa kehilangan kesan modern.\n\nBagian mana yang paling bikin kamu betah? Fasad, carport, atau rooftop? Komen di bawah 👇\n\nRencana bangun rumah 2027? Konsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#RumahTropis', '#DesainRumah', '#RumahModern', '#Rooftop', '#ArsitekTasikmalaya', '#ArsitekturIndonesia', '#RumahImpian', '#DesainFasad', '#Arsitektur'),
      tt='Rumah dikelilingi hijau, adem dari depan sampai rooftop 🌿 bagian mana favoritmu?\nDesain DAG Studio, visualisasi render.\n🎵 jazz\n#rumahtropis #desainrumah #rooftop #arsitek #dagdesign',
      fb='Rumah tropis yang baik tidak melawan iklim, tetapi bekerja bersamanya.\n\nDi ZM House, atap lebar meneduhkan dinding dari panas, bukaan besar menghadap taman agar udara mengalir, dan rooftop menjadi tempat favorit keluarga di sore hari. Hasilnya rumah yang terasa sejuk dan tetap modern.\n\nBagian mana yang paling Anda suka? Tulis di komentar.\n\nKonsultasi desain & bangun gratis tanpa ikatan: WhatsApp ' + WA + '\n' + AI + '\n#RumahTropis #DesainRumah #RumahModern #DAGStudioDesign',
      slots=[('facebook', 'reel', '2027-01-05 09:00', 'awareness'), ('tiktok', 'video', '2027-01-07 16:00', 'discovery'), ('instagram', 'reel', '2027-01-09 19:00', 'awareness')])

asset(id='ASSET-20270106-001', kind='carousel', pillar='education', name='5 hal yang sering terlupa saat bangun rumah',
      hook='5 hal yang sering terlupa saat bangun rumah', cta='Komen nomor', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Checklist', title='5 Hal yang Sering Terlupa Saat Bangun Rumah', sub='Nomor 3 paling sering bikin menyesal.', series='Simpan dulu'),
          dict(t='text', num='01', title='Titik stop kontak', body='Rencanakan per aktivitas: samping kasur, meja kerja, dapur, TV, dan area cuci. Menambah titik setelah dinding diplester berarti bongkar.'),
          dict(t='text', num='02', title='Jalur buangan AC', body='Pipa drain dan jalur pipa AC sebaiknya ditanam sebelum dinding diplester, supaya tidak ada pipa menempel di dinding.'),
          dict(t='text', num='03', title='Ruang simpan', body='Gudang, lemari tanam, atau ruang di bawah tangga. Tanpa ruang simpan, barang akan pindah ke ruang keluarga.'),
          dict(t='text', num='04', title='Carport yang benar-benar muat', body='Ukur mobil yang akan dipakai, lalu tambahkan ruang untuk membuka pintu dan berjalan di sampingnya.'),
          dict(t='text', num='05', title='Arah matahari', body='Kamar tidur, area jemur, dan bukaan besar ditempatkan dengan memperhatikan arah matahari supaya rumah tidak panas di sore hari.'),
          dict(t='cta', title='Semua ini dipikirkan di tahap desain.', body='Supaya tidak bongkar pasang saat sudah dibangun.', foot=['Simpan & kirim ke yang lagi rencana bangun.']),
      ],
      tt='5 hal yang sering terlupa saat bangun rumah 😩 nomor 3 paling sering bikin nyesel.\nKamu pernah lupa yang mana? Komen nomornya 👇\n🎵 jazz\n#bangunrumah #tipsrumah #desainrumah #arsitek #rumahminimalis',
      fb='Banyak pemilik rumah baru menyadari ada yang terlupa justru setelah rumahnya selesai. Berikut 5 hal yang paling sering kami temui:\n\n1. Titik stop kontak kurang. Rencanakan per aktivitas: samping kasur, meja kerja, dapur, TV, area cuci.\n2. Jalur buangan AC. Pipa sebaiknya ditanam sebelum dinding diplester.\n3. Ruang simpan. Tanpa gudang atau lemari tanam, barang akan menumpuk di ruang keluarga.\n4. Carport yang benar-benar muat, termasuk ruang untuk membuka pintu mobil.\n5. Arah matahari, supaya kamar dan bukaan besar tidak panas di sore hari.\n\nSemua ini sebenarnya bisa diselesaikan di tahap desain, sehingga tidak perlu bongkar pasang saat sudah dibangun.\n\nAda yang pernah mengalami salah satunya? Ceritakan di komentar.\nKonsultasi gratis: WhatsApp ' + WA + '\n#TipsBangunRumah #DesainRumah #BangunRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-06 09:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-08 17:00', 'discovery')])

asset(id='ASSET-20270108-001', kind='story', pillar='engagement', name='Story: budget rencana rumahmu?',
      hook='Budget rencana rumahmu di kisaran mana?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='photo', img='zm_teras_belakang.jpg', kicker='Pertanyaan jujur', title='Budget bangun rumahmu di kisaran mana?', body='A. Di bawah Rp500 juta\nB. Di atas Rp500 juta', dm='Balas lewat DM: A atau B?'),
              dict(t='cta', title='Apa pun jawabanmu, ada desainnya.', body='Kami bantu sesuaikan luas & spesifikasi dengan budget.', dm='Balas DM: HITUNG')],
      ig='Story 2 frame: polling budget via DM + CTA.',
      slots=[('instagram', 'story', '2027-01-08 19:00', 'engagement')])

asset(id='ASSET-20270110-001', kind='story', pillar='engagement', name='Story: pilih fasad HSN A atau B',
      hook='Fasad batu alam atau putih bersih?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='Kamu tim fasad yang mana?', opts=[('A', 'hsn_opsi6.png', 'Batu alam hangat'), ('B', 'hsn_opsi4.png', 'Putih bersih')]),
              dict(t='cta', title='Desain fasad bisa dilihat dulu sebelum dibangun.', body='Kami siapkan beberapa opsi untuk dibandingkan.', dm='Balas DM: FASAD')],
      ig='Story 2 frame (IG & FB): A/B fasad HSN, mendukung reel HSN minggu ini.',
      slots=[('instagram', 'story', '2027-01-10 19:00', 'engagement'), ('facebook', 'story', '2027-01-10 18:00', 'engagement')])

# ============================================================ MINGGU 3 (11–17 Jan)
asset(id='ASSET-20261224-001', kind='existing', pillar='education', name='Seri Detail #1 TT video (row 59)', media='1fDDy5shIH_NSHji0d06Hy-Vfr3b7BP1D',
      hook='3 detail kecil yang bikin rumah terasa mahal', cta='Komen 1/2/3', label='visualisasi AI', reschedule={59: '2027-01-11 17:00'}, slots=[])

asset(id='ASSET-20270111-001', kind='carousel', pillar='education', name='1 lantai atau 2 lantai? Untung-ruginya',
      hook='Rumah 1 lantai atau 2 lantai, mana yang lebih masuk akal?', cta='Komen 1 atau 2', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Tanya Arsitek #3', title='1 Lantai atau 2 Lantai?', sub='Bukan soal gengsi. Ini hitungannya.', series='Edukasi'),
          dict(t='table', kicker='Biaya bangun per m² (estimasi)', title='2 lantai lebih mahal per m²', head=('Tipe', 'Per m²'), rows=[('1 lantai, spek standar', '± Rp4,33 jt'), ('2 lantai, banyak bagian melayang', '± Rp5,4 jt', True)], note='Penyebabnya struktur: kolom & balok lebih besar, plat lantai, dan tangga.'),
          dict(t='text', num='1', kicker='Pilih 1 lantai jika', title='Lahan cukup luas', bullets=['Biaya per m² lebih rendah.', 'Tanpa tangga, nyaman untuk orang tua dan anak kecil.', 'Perawatan atap & fasad lebih mudah.']),
          dict(t='text', num='2', kicker='Pilih 2 lantai jika', title='Lahan terbatas', bullets=['Hemat lahan: sisa tanah bisa jadi taman atau carport.', 'Zona privat (kamar) terpisah dari zona tamu.', 'Bisa dibangun bertahap bila struktur disiapkan dari awal.']),
          dict(t='text', num='+', title='Jalan tengah', body='Bangun 1 lantai dulu dengan struktur yang sudah dihitung untuk lantai 2. Saat budget siap, tinggal naik tanpa bongkar besar.', note='Struktur untuk lantai 2 harus direncanakan sejak awal oleh perencana, bukan ditambah belakangan.'),
          dict(t='cta', title='Bingung pilih yang mana?', body='Kirim ukuran lahan & kebutuhan ruang. Kami bantu bandingkan dua-duanya.', disclaimer='*Estimasi Des 2026, tidak mengikat.'),
      ],
      ig='Rumah 1 lantai atau 2 lantai? 🤔\n\nBanyak yang mengira 2 lantai otomatis lebih hemat karena “luas tanahnya sama”. Faktanya, biaya per m² rumah 2 lantai bisa lebih tinggi:\n\n🏠 1 lantai, spek standar: ± Rp4,33 jt/m²\n🏢 2 lantai, banyak bagian melayang: ± Rp5,4 jt/m²\n\nKenapa? Karena strukturnya lebih berat: kolom & balok lebih besar, ada plat lantai, dan tangga.\n\nPilih 1 lantai kalau lahan cukup luas dan ingin rumah yang ramah untuk orang tua. Pilih 2 lantai kalau lahan terbatas dan ingin zona privat terpisah.\n\nAda jalan tengahnya juga: bangun 1 lantai dulu dengan struktur yang sudah disiapkan untuk lantai 2. Geser sampai slide 5.\n\nKamu tim 1 lantai atau 2 lantai? Komen 1 atau 2 👇\nBandingkan untuk lahanmu: WA ' + WA + '\n\n' + DISC + '\n' + ig_tags('#TanyaArsitek', '#Rumah1Lantai', '#Rumah2Lantai', '#BiayaBangunRumah', '#BangunRumah', '#DesainRumah', '#ArsitekTasikmalaya', '#TipsBangunRumah'),
      tt='Rumah 1 lantai vs 2 lantai, mana yang lebih masuk akal? 🤔 slide 5 ada jalan tengahnya.\nKamu tim 1 atau 2? Komen 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#rumah1lantai #rumah2lantai #bangunrumah #tanyaarsitek #arsitek',
      fb='Rumah 1 lantai atau 2 lantai: mana yang lebih masuk akal untuk keluarga Anda?\n\nBanyak yang mengira 2 lantai otomatis lebih hemat. Faktanya, biaya per m² rumah 2 lantai bisa lebih tinggi karena strukturnya lebih berat: kolom dan balok lebih besar, ada plat lantai, dan tangga. Sebagai gambaran, estimasi DAG untuk rumah 1 lantai spesifikasi standar sekitar Rp4,33 juta/m², sedangkan 2 lantai dengan banyak bagian melayang sekitar Rp5,4 juta/m².\n\n1 lantai cocok bila lahan cukup luas dan ada anggota keluarga lanjut usia. 2 lantai cocok bila lahan terbatas dan Anda ingin zona privat terpisah dari area tamu.\n\nJalan tengahnya: bangun 1 lantai dulu dengan struktur yang sudah direncanakan untuk lantai 2, lalu lanjutkan saat budget siap.\n\nIngin dibandingkan untuk lahan Anda? WhatsApp ' + WA + '\n' + DISC + '\n#Rumah2Lantai #BiayaBangunRumah #TanyaArsitek #DAGStudioDesign',
      slots=[('instagram', 'carousel', '2027-01-11 14:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-13 17:00', 'discovery'), ('facebook', 'album', '2027-01-15 10:00', 'consideration')])

asset(id='ASSET-20270112-001', kind='showcase', pillar='portfolio', name='Reel Ruko & Kantor Singaparna',
      project='Ruko Singaparna', hook='Ruko tidak harus kaku.', hook_sub='Fasad charcoal yang tegas, kantor yang hangat di dalam.', label='render/visualisasi AI dari desain DAG',
      scenes=[('ruko_fasad_depan.png', 'Fasad', 'in', .5), ('ruko_fasad_samping.png', 'Sisi Samping', 'pan_r', .5), ('ruko_kantor.png', 'Area Kerja', 'pan_l', .5), ('ruko_hall.png', 'Hall Lantai 2', 'in', .5)],
      cta='WA / komen USAHA',
      ig='Ruko tidak harus kaku. 🏢\n\nUntuk ruko dan kantor di Singaparna ini, kami memakai fasad charcoal yang tegas dengan garis putih yang rapi, pagar panel berlubang yang tetap memberi privasi, dan ruang dalam yang hangat: lantai karpet abu, meja kayu, dan cahaya alami dari jendela besar.\n\nHasilnya tempat kerja yang membuat tim betah, dan tampak depan yang membuat orang ingat.\n\nPunya rencana ruko, kantor, atau tempat usaha? Komen USAHA, atau konsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#DesainRuko', '#DesainKantor', '#InteriorKantor', '#Ruko', '#ArsitekTasikmalaya', '#ArsitekturIndonesia', '#OfficeDesign', '#FasadModern'),
      tt='Ruko nggak harus kaku 🏢 fasad charcoal di luar, kantor hangat di dalam.\nRencana bangun tempat usaha? Komen USAHA 👇\n🎵 jazz\n#desainruko #desainkantor #ruko #arsitek #dagdesign',
      fb='Tempat usaha adalah wajah pertama bisnis Anda.\n\nUntuk ruko dan kantor ini, kami memakai fasad charcoal yang tegas dengan garis putih yang rapi, pagar panel berlubang yang tetap memberi privasi, dan ruang kerja yang hangat dengan cahaya alami dari jendela besar.\n\nSedang merencanakan ruko, kantor, kafe, atau toko? Konsultasikan dengan kami, gratis tanpa ikatan: WhatsApp ' + WA + '\n' + AI + '\n#DesainRuko #DesainKantor #ArsitekTasikmalaya #DAGStudioDesign',
      slots=[('instagram', 'reel', '2027-01-12 19:00', 'awareness'), ('facebook', 'reel', '2027-01-14 09:00', 'awareness'), ('tiktok', 'video', '2027-01-16 09:00', 'discovery')])

asset(id='ASSET-20270113-001', kind='carousel', pillar='education', name='3 trik zoning rumah kecil',
      hook='Rumah kecil terasa lega? Kuncinya di zoning', cta='Simpan / komen ZONA', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Tren rumah 2027', title='3 Trik Zoning Biar Rumah Kecil Terasa Lega', sub='Luasnya sama. Rasanya beda.', series='Edukasi', dark=True),
          dict(t='text', num='01', title='Pisahkan 3 zona', body='Zona publik (teras, ruang tamu), zona keluarga (ruang keluarga, dapur), dan zona privat (kamar). Tamu tidak perlu melewati area privat.'),
          dict(t='text', num='02', title='Satukan ruang bersama', body='Ruang keluarga, makan, dan dapur dibuat terbuka tanpa sekat. Mata melihat lebih jauh, ruang terasa lebih besar, obrolan keluarga tidak terputus.'),
          dict(t='text', num='03', title='Pinjam cahaya & udara', body='Void, jendela tinggi, atau taman kecil di tengah rumah membuat cahaya dan udara masuk sampai ke ruang terdalam.'),
          dict(t='text', num='+', title='Bonus: penyimpanan tanam', body='Lemari tanam dan storage di bawah tangga menjaga ruang tetap lapang karena barang punya tempat sendiri.'),
          dict(t='cta', title='Lahan kecil? Justru perlu desain.', body='Kirim ukuran lahanmu, kami bantu atur zonanya.'),
      ],
      ig='Rumah kecil terasa lega? Kuncinya bukan di luas, tapi di zoning. 📐\n\n1️⃣ Pisahkan 3 zona: publik, keluarga, dan privat. Tamu tidak perlu lewat depan kamar.\n2️⃣ Satukan ruang bersama: ruang keluarga, makan, dan dapur tanpa sekat. Pandangan lebih jauh, ruang terasa lebih besar.\n3️⃣ Pinjam cahaya & udara lewat void, jendela tinggi, atau taman kecil di tengah rumah.\n➕ Bonus: penyimpanan tanam supaya barang punya tempatnya sendiri.\n\nSimpan buat referensi, dan kirim ke yang lagi cari rumah mungil 🏡\nLahanmu berapa ukuran? Tulis di komentar, kami kasih saran zonanya.\n\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n' + ig_tags('#RumahKecil', '#RumahMungil', '#DesainRumah', '#TipsRumah', '#Zoning', '#RumahMinimalis', '#InteriorRumah', '#ArsitekTasikmalaya', '#Tren2027'),
      tt='Rumah kecil tapi terasa lega? Ini 3 trik zoning dari arsitek 📐\nUkuran lahanmu berapa? Komen, kami kasih saran 👇\n🎵 jazz\n#rumahkecil #desainrumah #tipsrumah #arsitek #rumahminimalis',
      fb='Rumah kecil bisa terasa lega bila zoningnya tepat. Tiga prinsip yang sering kami terapkan:\n\n1. Pisahkan tiga zona: publik (teras, ruang tamu), keluarga (ruang keluarga, dapur), dan privat (kamar).\n2. Satukan ruang bersama tanpa sekat, sehingga pandangan lebih jauh dan ruang terasa lebih besar.\n3. Hadirkan cahaya dan udara lewat void, jendela tinggi, atau taman kecil di tengah rumah.\n\nTambahan: lemari tanam dan storage di bawah tangga agar ruang tetap rapi.\n\nPunya lahan terbatas? Kirim ukurannya ke WhatsApp ' + WA + ', kami bantu rancang zonanya.\n#RumahKecil #DesainRumah #TipsRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-11 09:00', 'consideration'), ('instagram', 'carousel', '2027-01-13 12:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-17 09:00', 'discovery')])

asset(id='ASSET-20270112-002', kind='edu', pillar='education', name='Reel edukasi: urutan bangun rumah dari nol',
      hook='Bangun rumah dari nol, urutannya begini.', cta='Simpan / komen URUTAN', label='motion graphic di atas render DAG (blur)',
      scenes=[
          dict(img='ruko_fasad_samping.png', dur=3.2, kicker='Tanya Arsitek', title='Bangun rumah dari nol, urutannya begini.', y=620, size=96),
          dict(img='kopi_outdoor.png', dur=3.8, kicker='Tahap 1', big='01', title='Survei & ukur lahan', lines=['Ukuran, kontur, akses jalan, arah matahari.']),
          dict(img='kopi_indoor.png', dur=3.8, kicker='Tahap 2', big='02', title='Desain & gambar kerja', lines=['Denah, tampak, 3D, lalu gambar kerja untuk tukang.']),
          dict(img='ruko_kantor.png', dur=3.8, kicker='Tahap 3', big='03', title='RAB & kontrak', lines=['Volume, harga satuan, spesifikasi, jadwal termin.']),
          dict(img='kopi_bar.png', dur=3.8, kicker='Tahap 4', big='04', title='Pondasi & struktur', lines=['Pondasi, sloof, kolom, balok, plat lantai.']),
          dict(img='ruko_hall.png', dur=3.8, kicker='Tahap 5', big='05', title='Atap, dinding, listrik & pipa', lines=['Instalasi ditanam sebelum dinding diplester.']),
          dict(img='kopi_belakang.png', dur=3.8, kicker='Tahap 6', big='06', title='Finishing & serah terima', lines=['Lantai, cat, plafon, kusen, lalu cek bersama sebelum serah terima.']),
          dict(img='ruko_fasad_depan.png', dur=3.4, kicker='Intinya', title='Desain yang matang bikin semua tahap lebih lancar.', lines=['Simpan video ini sebagai checklist.']),
      ],
      ig='Bangun rumah dari nol, urutannya begini 👷‍♂️\n\n1. Survei & ukur lahan\n2. Desain & gambar kerja\n3. RAB & kontrak\n4. Pondasi & struktur\n5. Atap, dinding, listrik & pipa\n6. Finishing & serah terima\n\nYang paling sering dilewati? Tahap 2 dan 3. Padahal di situlah biaya dan hasil akhir ditentukan.\n\nSimpan video ini, lalu komen URUTAN kalau mau versi checklist-nya 👇\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n\nLatar: render desain DAG Studio.\n' + JAZZ + '\n' + ig_tags('#BangunRumah', '#TahapanBangunRumah', '#TanyaArsitek', '#TipsBangunRumah', '#Konstruksi', '#RABRumah', '#ArsitekTasikmalaya'),
      tt='Urutan bangun rumah dari nol 👷 tahap 2 & 3 paling sering dilewati.\nSimpan biar nggak lupa 👇\n🎵 jazz\n#bangunrumah #tahapanbangunrumah #tanyaarsitek #konstruksi #arsitek',
      fb='Membangun rumah akan jauh lebih tenang bila Anda tahu urutannya sejak awal:\n\n1. Survei dan ukur lahan\n2. Desain dan gambar kerja\n3. RAB dan kontrak\n4. Pondasi dan struktur\n5. Atap, dinding, listrik dan pipa\n6. Finishing dan serah terima\n\nTahap 2 dan 3 paling sering dilewati, padahal di situlah biaya dan kualitas hasil akhir ditentukan.\n\nSedang merencanakan pembangunan? Konsultasi gratis: WhatsApp ' + WA + '\n#BangunRumah #TahapanBangunRumah #Konstruksi #DAGStudioDesign',
      slots=[('tiktok', 'video', '2027-01-12 16:00', 'discovery'), ('instagram', 'reel', '2027-01-14 19:00', 'consideration'), ('facebook', 'reel', '2027-01-16 09:00', 'consideration')])

asset(id='ASSET-20270112-003', kind='showcase', pillar='portfolio', name='Reel Kopi Langkah — interior & outdoor kafe',
      project='Kopi Langkah', hook='Kafe yang bikin orang', hook_sub='ingin duduk lebih lama.', label='render/visualisasi AI dari desain DAG',
      scenes=[('kopi_bar.png', 'Bar', 'in', .5), ('kopi_indoor.png', 'Area Indoor', 'pan_r', .5), ('kopi_outdoor.png', 'Taman Outdoor', 'pan_l', .5), ('kopi_belakang.png', 'Area Belakang', 'out', .5)],
      cta='Komen KAFE / WA',
      ig='Kafe yang bikin orang ingin duduk lebih lama. ☕\n\nDi Kopi Langkah, kami memakai dinding bertekstur, kayu hangat, lampu lampion yang lembut, dan taman outdoor beralas batu koral dengan tangga putar sebagai titik fokus. Pencahayaan diatur bertingkat supaya suasana malamnya tetap intim.\n\nKamu paling betah duduk di mana: bar, indoor, atau taman outdoor? Komen di bawah 👇\n\nPunya rencana kafe atau tempat usaha? Konsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#DesainKafe', '#InteriorKafe', '#CafeDesign', '#CoffeeShop', '#DesainInterior', '#ArsitekTasikmalaya', '#OutdoorCafe', '#Hospitality'),
      tt='Kafe yang bikin betah lama ☕ kamu pilih duduk di bar, indoor, atau taman?\n🎵 jazz\n#desainkafe #interiorkafe #coffeeshop #arsitek #dagdesign',
      fb='Suasana adalah alasan orang kembali ke sebuah kafe.\n\nUntuk Kopi Langkah, kami menggabungkan dinding bertekstur, kayu yang hangat, lampu lampion yang lembut, dan taman outdoor beralas batu koral. Pencahayaannya dibuat bertingkat agar suasana malam tetap intim.\n\nMerencanakan kafe, resto, atau tempat usaha? Konsultasi gratis: WhatsApp ' + WA + '\n' + AI + '\n#DesainKafe #InteriorKafe #CoffeeShop #DAGStudioDesign',
      slots=[('facebook', 'reel', '2027-01-12 09:00', 'awareness'), ('tiktok', 'video', '2027-01-14 16:00', 'discovery'), ('instagram', 'reel', '2027-01-16 19:00', 'awareness')])

asset(id='ASSET-20270113-002', kind='carousel', pillar='education', name='Checklist sebelum renovasi rumah',
      hook='Sebelum renovasi, cek 6 hal ini dulu', cta='Komen RENOV', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Checklist', title='Sebelum Renovasi, Cek 6 Hal Ini Dulu', sub='Supaya budget tidak bocor di tengah jalan.', series='Simpan dulu'),
          dict(t='text', num='01', title='Kondisi struktur', body='Cek retak di dinding dan balok, rembesan, dan atap bocor. Masalah struktur diselesaikan dulu sebelum mempercantik.'),
          dict(t='text', num='02', title='Prioritas & budget', body='Tulis apa yang wajib, apa yang bisa menyusul. Sisihkan dana cadangan untuk temuan tak terduga saat bongkar.'),
          dict(t='text', num='03', title='Ukur & foto kondisi lama', body='Ukuran ruang, posisi kolom, jalur pipa dan listrik. Data ini jadi dasar desain renovasi.'),
          dict(t='text', num='04', title='Biaya bongkar', body='Bongkaran juga pekerjaan yang dihitung: tenaga, buang puing, dan perbaikan bagian yang ikut rusak.'),
          dict(t='text', num='05', title='Tinggal di mana selama renovasi?', body='Renovasi besar membuat rumah berdebu dan bising. Rencanakan tahapan atau tempat tinggal sementara.'),
          dict(t='text', num='06', title='Cek perizinan', body='Bila renovasi mengubah struktur atau fasad, tanyakan ke dinas setempat apakah perlu PBG.'),
          dict(t='cta', title='Renovasi tanpa drama dimulai dari desain.', body='Kirim foto kondisi rumahmu, kami bantu petakan pekerjaannya.'),
      ],
      tt='Mau renovasi? Cek 6 hal ini dulu biar budget nggak bocor 🔨\nKomen RENOV kalau rumahmu lagi butuh 👇\n🎵 jazz\n#renovasirumah #tipsrenovasi #rumahlama #arsitek #bangunrumah',
      fb='Renovasi sering kali lebih rumit daripada membangun baru. Sebelum mulai, cek enam hal ini:\n\n1. Kondisi struktur: retak, rembesan, atap bocor.\n2. Prioritas dan budget, termasuk dana cadangan.\n3. Ukur dan foto kondisi lama: posisi kolom, jalur pipa dan listrik.\n4. Biaya bongkar: tenaga, buang puing, dan perbaikan bagian yang ikut rusak.\n5. Rencana tempat tinggal selama renovasi.\n6. Perizinan: bila mengubah struktur atau fasad, tanyakan ke dinas setempat apakah perlu PBG.\n\nRumah Anda perlu direnovasi? Kirim fotonya ke WhatsApp ' + WA + ', kami bantu petakan pekerjaannya.\n#RenovasiRumah #TipsRenovasi #DesainRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-13 09:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-15 17:00', 'discovery')])

asset(id='ASSET-20270115-001', kind='story', pillar='engagement', name='Story: kafe bar atau taman?',
      hook='Kamu tipe duduk di bar atau di taman?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='Kalau ngopi, kamu duduk di mana?', opts=[('A', 'kopi_bar.png', 'Dekat bar'), ('B', 'kopi_outdoor.png', 'Taman outdoor')]),
              dict(t='cta', title='Mau bangun kafe atau tempat usaha?', body='Kami rancang suasananya, dari fasad sampai lampu.', dm='Balas DM: USAHA')],
      ig='Story 2 frame: A/B kafe, mendukung reel Kopi Langkah.',
      slots=[('instagram', 'story', '2027-01-15 19:00', 'engagement')])

asset(id='ASSET-20270117-001', kind='story', pillar='engagement', name='Story: 1 atau 2 lantai (lanjutan carousel)',
      hook='Kamu tim 1 lantai atau 2 lantai?', cta='Balas DM A/B', label='teks',
      frames=[dict(t='photo', img='ruko_fasad_samping.png', kicker='Lanjutan Tanya Arsitek #3', title='Kamu tim 1 lantai atau 2 lantai?', body='A. 1 lantai, lahan cukup\nB. 2 lantai, lahan terbatas', dm='Balas lewat DM: A atau B?'),
              dict(t='cta', title='Kami bantu bandingkan untuk lahanmu.', body='Kirim ukuran lahan & daftar ruang.', dm='Balas DM: BANDINGKAN')],
      ig='Story 2 frame (IG & FB).',
      slots=[('instagram', 'story', '2027-01-17 19:00', 'engagement'), ('facebook', 'story', '2027-01-17 18:00', 'engagement')])

# ============================================================ MINGGU 4 (18–24 Jan)
asset(id='ASSET-20270118-001', kind='carousel', pillar='education', name='5 red flag saat memilih kontraktor',
      hook='5 tanda bahaya saat memilih kontraktor', cta='Komen nomor', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Jangan sampai menyesal', title='5 Red Flag Saat Memilih Kontraktor', sub='Nomor 2 paling sering terjadi.', series='Edukasi', dark=True),
          dict(t='text', num='01', title='Tidak ada RAB tertulis', body='Hanya menyebut harga borongan per m² tanpa rincian volume dan harga satuan. Sulit dicek, mudah berubah.'),
          dict(t='text', num='02', title='Minta DP besar tanpa termin jelas', body='Pembayaran sebaiknya mengikuti progres pekerjaan yang bisa dicek bersama, bukan di depan.'),
          dict(t='text', num='03', title='Tanpa gambar kerja & kontrak', body='Tanpa gambar dan kontrak, tidak ada acuan bila hasil tidak sesuai.'),
          dict(t='text', num='04', title='Spesifikasi material tidak dirinci', body='Merek, tipe, dan ukuran material harus tertulis. Kalau tidak, kualitas bisa diganti diam-diam.'),
          dict(t='text', num='05', title='Tidak bisa menunjukkan proyek nyata', body='Minta lihat proyek yang sedang atau sudah dikerjakan, bukan hanya foto dari internet.'),
          dict(t='cta', title='Di DAG, semuanya tertulis.', body='RAB rinci, gambar kerja, spesifikasi material, dan termin sesuai progres.'),
      ],
      ig='5 red flag saat memilih kontraktor 🚩\n\n1️⃣ Tidak ada RAB tertulis, cuma harga borongan per m²\n2️⃣ Minta DP besar tanpa termin yang jelas\n3️⃣ Tidak ada gambar kerja dan kontrak\n4️⃣ Spesifikasi material tidak dirinci\n5️⃣ Tidak bisa menunjukkan proyek nyata\n\nSatu saja muncul, tanyakan lebih jauh. Dua atau lebih, pertimbangkan ulang.\n\nPernah mengalami salah satunya? Komen nomornya 👇 dan kirim ke teman yang mau bangun rumah.\n\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n' + ig_tags('#Kontraktor', '#KontraktorRumah', '#TipsBangunRumah', '#BangunRumah', '#RABRumah', '#Renovasi', '#ArsitekTasikmalaya', '#TanyaArsitek'),
      tt='5 red flag kontraktor 🚩 nomor 2 paling sering kejadian.\nPernah ngalamin? Komen nomornya 👇\n🎵 jazz\n#kontraktor #bangunrumah #tipsbangunrumah #renovasi #arsitek',
      fb='Memilih kontraktor adalah keputusan besar. Waspadai lima tanda ini:\n\n1. Tidak ada RAB tertulis, hanya harga borongan per m².\n2. Meminta DP besar tanpa termin yang jelas.\n3. Tidak ada gambar kerja dan kontrak.\n4. Spesifikasi material tidak dirinci.\n5. Tidak bisa menunjukkan proyek nyata.\n\nDi DAG Studio, RAB, gambar kerja, spesifikasi material, dan termin pembayaran sesuai progres selalu tertulis sejak awal.\n\nKonsultasi gratis: WhatsApp ' + WA + '\n#Kontraktor #TipsBangunRumah #BangunRumah #DAGStudioDesign',
      slots=[('instagram', 'carousel', '2027-01-18 14:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-20 17:00', 'discovery'), ('facebook', 'album', '2027-01-22 10:00', 'consideration')])

asset(id='ASSET-20270118-002', kind='chat', pillar='education', name='TT chat: POV budget 300 jt mau 2 lantai',
      hook='POV: budget 300 juta, maunya 2 lantai', cta='Komen budget', label='grafis teks (chat)',
      slides=[
          dict(t='chat', top='POV: budget 300 juta, maunya rumah 2 lantai', msgs=[('k', 'Kak, budget 300 jt bisa rumah 2 lantai 4 kamar?'), ('a', 'Bisa kami hitung dulu ya. Estimasi kami untuk 2 lantai sekitar Rp5,4 jt/m², jadi 300 jt kira-kira 55 m² total.')]),
          dict(t='chat', msgs=[('k', 'Yah, kecil ya kak'), ('a', 'Ada 3 opsi: spek diturunkan (mulai Rp3,85 jt/m²), bentuk dibuat lebih sederhana, atau bangun bertahap.'), ('a', 'Lantai 1 dulu, strukturnya sudah disiapkan untuk lantai 2.')]),
          dict(t='chat', msgs=[('k', 'Bertahap boleh juga kak!'), ('a', 'Kirim ukuran lahannya, kami bantu atur supaya 4 kamarnya tetap masuk di rencana akhir.')], bottom='Budget kamu berapa? Komen, kami bantu kira-kira luasnya. *Estimasi Des 2026, tidak mengikat.'),
      ],
      tt='POV: budget 300 juta tapi maunya 2 lantai 4 kamar 😅 ternyata ada jalan tengahnya.\nBudget kamu berapa? Komen 👇\n*Estimasi Des 2026, tidak mengikat.\n🎵 jazz\n#budgetrumah #rumah2lantai #bangunrumah #tanyaarsitek #arsitek',
      slots=[('tiktok', 'photo_carousel', '2027-01-18 17:00', 'discovery')])

asset(id='ASSET-20270119-001', kind='showcase', pillar='portfolio', name='Reel GEGE House — beton & roster terakota',
      project='GEGE House', hook='Beton, roster terakota,', hook_sub='dan taman kecil yang selalu teduh.', label='render/visualisasi AI dari desain DAG',
      scenes=[('gege_fasad.png', 'Fasad', 'in', .5), ('gege_carport.png', 'Carport', 'out', .5), ('gege_taman.png', 'Taman Samping', 'pan_r', .5), ('gege_void.png', 'Void & Kamar', 'in', .5), ('gege_interior.png', 'Interior', 'pan_l', .5)],
      cta='Komen ROSTER / WA',
      ig='Beton, roster terakota, dan taman kecil yang selalu teduh. 🧱🌿\n\nGEGE House dibuat jujur pada materialnya: dinding beton ekspos, pintu kayu, dan roster terakota yang menjadi “kulit kedua” rumah. Roster ini menyaring panas dan pandangan dari jalan, tapi tetap membiarkan angin dan cahaya masuk ke taman samping dan kamar.\n\nRumah 1 lantai yang sederhana, tapi punya karakter kuat.\n\nKamu suka roster terakota di fasad? Komen ROSTER 👇\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#Roster', '#RosterTerakota', '#BetonEkspos', '#RumahTropis', '#Rumah1Lantai', '#DesainRumah', '#ArsitekTasikmalaya', '#ArsitekturTropis'),
      tt='Roster terakota + beton ekspos = rumah adem dan berkarakter 🧱🌿\nSuka nggak? Komen ROSTER 👇\n🎵 jazz\n#roster #betonekspos #rumahtropis #arsitek #dagdesign',
      fb='Material yang jujur sering kali paling tahan lama.\n\nGEGE House memakai dinding beton ekspos, pintu kayu, dan roster terakota sebagai kulit kedua. Roster menyaring panas dan pandangan dari jalan, tetapi tetap membiarkan angin dan cahaya masuk ke taman samping dan kamar tidur.\n\nTertarik memakai roster untuk rumah Anda? Konsultasi gratis: WhatsApp ' + WA + '\n' + AI + '\n#Roster #RumahTropis #DesainRumah #DAGStudioDesign',
      slots=[('instagram', 'reel', '2027-01-19 19:00', 'awareness'), ('facebook', 'reel', '2027-01-21 09:00', 'awareness'), ('tiktok', 'video', '2027-01-23 09:00', 'discovery')])

asset(id='ASSET-20270120-001', kind='carousel', pillar='education', name='Kamus RAB: 8 istilah yang wajib dipahami',
      hook='Baca RAB bikin pusing? Pahami 8 istilah ini', cta='Simpan / komen RAB', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Kamus RAB', title='8 Istilah RAB yang Wajib Kamu Pahami', sub='Biar nggak cuma ngangguk saat baca penawaran.', series='Simpan dulu'),
          dict(t='text', kicker='Istilah 1 & 2', title='Volume & harga satuan', bullets=['Volume: banyaknya pekerjaan (m², m³, kg, titik).', 'Harga satuan: biaya per satu satuan pekerjaan, sudah termasuk bahan dan upah.']),
          dict(t='text', kicker='Istilah 3 & 4', title='Analisa & pekerjaan persiapan', bullets=['Analisa harga satuan: rincian bahan, upah, dan alat penyusun harga satuan.', 'Pekerjaan persiapan: pembersihan lahan, bouwplank, direksi keet, air & listrik kerja.']),
          dict(t='text', kicker='Istilah 5 & 6', title='Struktur bawah & struktur atas', bullets=['Struktur bawah: pondasi dan sloof.', 'Struktur atas: kolom, balok, plat lantai, dan tangga.']),
          dict(t='text', kicker='Istilah 7 & 8', title='MEP & pekerjaan tambah-kurang', bullets=['MEP: instalasi listrik, air bersih, dan air kotor.', 'Pekerjaan tambah-kurang: perubahan dari kontrak awal yang dihitung dan disepakati tertulis.']),
          dict(t='cta', title='RAB yang baik bisa kamu cek sendiri.', body='Minta kami jelaskan RAB rumahmu baris demi baris.'),
      ],
      ig='Baca RAB bikin pusing? Pahami 8 istilah ini dulu 📑\n\n• Volume\n• Harga satuan\n• Analisa harga satuan\n• Pekerjaan persiapan\n• Struktur bawah\n• Struktur atas\n• MEP\n• Pekerjaan tambah-kurang\n\nPenjelasan lengkapnya ada di slide. Dengan paham istilah ini, kamu bisa membandingkan penawaran dengan lebih adil, bukan sekadar mencari angka termurah.\n\nIstilah mana yang paling sering bikin bingung? Komen 👇 Simpan post ini untuk dibuka saat menerima penawaran.\n\nMinta RAB yang rinci dan bisa dicek: WA ' + WA + '\n' + ig_tags('#RAB', '#RABRumah', '#BiayaBangunRumah', '#Konstruksi', '#TanyaArsitek', '#BangunRumah', '#TipsBangunRumah', '#ArsitekTasikmalaya'),
      tt='Istilah RAB yang wajib kamu tahu sebelum tanda tangan kontrak 📑\nYang paling bikin bingung yang mana? Komen 👇\n🎵 jazz\n#rab #rabrumah #bangunrumah #tanyaarsitek #konstruksi',
      fb='Rencana Anggaran Biaya (RAB) adalah dokumen terpenting sebelum membangun. Delapan istilah ini membantu Anda membacanya:\n\n• Volume: banyaknya pekerjaan (m², m³, kg, titik).\n• Harga satuan: biaya per satuan pekerjaan, termasuk bahan dan upah.\n• Analisa harga satuan: rincian bahan, upah, dan alat penyusun harga satuan.\n• Pekerjaan persiapan: pembersihan lahan, bouwplank, air dan listrik kerja.\n• Struktur bawah: pondasi dan sloof.\n• Struktur atas: kolom, balok, plat lantai, dan tangga.\n• MEP: instalasi listrik, air bersih, dan air kotor.\n• Pekerjaan tambah-kurang: perubahan dari kontrak awal yang dihitung dan disepakati tertulis.\n\nIngin RAB rumah Anda dijelaskan baris demi baris? WhatsApp ' + WA + '\n#RABRumah #BiayaBangunRumah #Konstruksi #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-18 09:00', 'consideration'), ('instagram', 'carousel', '2027-01-20 12:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-24 09:00', 'discovery')])

asset(id='ASSET-20270119-002', kind='edu', pillar='technology', name='Reel edukasi: 5 cara rumah tropis tetap sejuk',
      hook='Rumah adem tanpa AC 24 jam? Ini caranya.', cta='Komen SEJUK', label='motion graphic di atas render DAG (blur)',
      scenes=[
          dict(img='gege_taman.png', dur=3.2, kicker='Rumah tropis', title='Rumah adem tanpa AC seharian? Ini caranya.', y=620, size=92),
          dict(img='gege_fasad.png', dur=3.8, big='01', title='Ventilasi silang', lines=['Bukaan di dua sisi ruang supaya angin bisa lewat.']),
          dict(img='ima_depan.png', dur=3.8, big='02', title='Teritis lebar', lines=['Atap yang menjorok meneduhkan dinding & jendela dari matahari.']),
          dict(img='gege_void.png', dur=3.8, big='03', title='Roster & kulit kedua', lines=['Menyaring panas dan pandangan, angin tetap masuk.']),
          dict(img='ima_teras.png', dur=3.8, big='04', title='Void & bukaan atas', lines=['Udara panas naik dan keluar lewat bukaan tinggi.']),
          dict(img='gege_carport.png', dur=3.8, big='05', title='Taman & material terang', lines=['Tanaman dan warna terang mengurangi panas yang diserap.']),
          dict(img='ima_jalan.png', dur=3.4, kicker='Intinya', title='Sejuk itu dirancang, bukan kebetulan.', lines=['Komen SEJUK untuk konsultasi rumah tropis.']),
      ],
      ig='Rumah adem tanpa AC seharian? Bisa, kalau dirancang dari awal 🌬️\n\n1. Ventilasi silang\n2. Teritis atap yang lebar\n3. Roster atau kulit kedua\n4. Void dan bukaan atas\n5. Taman dan material terang\n\nSemua contoh di video ini dari desain DAG Studio. Prinsip yang sama bisa diterapkan di rumah kecil sekalipun.\n\nRumahmu sekarang panas di jam berapa? Komen 👇 atau komen SEJUK untuk konsultasi.\nWA ' + WA + ' (gratis, tanpa ikatan)\n\nLatar: render desain DAG Studio.\n' + JAZZ + '\n' + ig_tags('#RumahTropis', '#RumahAdem', '#RumahSejuk', '#ArsitekturTropis', '#Roster', '#DesainRumah', '#HematEnergi', '#ArsitekTasikmalaya'),
      tt='Rumah adem tanpa AC seharian 🌬️ 5 trik arsitek tropis.\nRumahmu panas jam berapa? Komen 👇\n🎵 jazz\n#rumahtropis #rumahadem #arsitek #desainrumah #roster',
      fb='Rumah yang sejuk tidak harus bergantung pada AC sepanjang hari. Lima prinsip yang kami terapkan di desain rumah tropis:\n\n1. Ventilasi silang agar angin bisa mengalir.\n2. Teritis atap yang lebar untuk meneduhkan dinding dan jendela.\n3. Roster atau kulit kedua untuk menyaring panas.\n4. Void dan bukaan atas agar udara panas keluar.\n5. Taman dan material berwarna terang.\n\nIngin rumah yang lebih sejuk? Konsultasi gratis: WhatsApp ' + WA + '\n#RumahTropis #RumahAdem #DesainRumah #DAGStudioDesign',
      slots=[('tiktok', 'video', '2027-01-19 16:00', 'discovery'), ('instagram', 'reel', '2027-01-21 19:00', 'consideration'), ('facebook', 'reel', '2027-01-23 09:00', 'consideration')])

asset(id='ASSET-20270119-003', kind='showcase', pillar='portfolio', name='Reel IMA House — fasad kayu & panel hitam',
      project='IMA House', hook='Rumah di jalan kampung', hook_sub='yang tetap tenang dan privat.', label='render/visualisasi AI dari desain DAG',
      scenes=[('ima_depan.png', 'Fasad', 'in', .5), ('ima_jalan.png', 'Dari Jalan', 'pan_l', .4), ('ima_fasad.png', 'Fasad Samping', 'pan_r', .5), ('ima_teras.png', 'Teras Dalam', 'out', .5)],
      cta='WA / komen PRIVAT',
      ig='Rumah di jalan kampung yang tetap tenang dan privat. 🌳\n\nIMA House menghadap jalan yang ramai, jadi fasadnya kami rancang berlapis: kisi kayu di lantai atas, panel hitam berlubang sebagai pagar, dan teras dalam yang terbuka ke langit. Dari luar terlihat rapi dan tertutup, dari dalam tetap terang dan lega.\n\nRumahmu juga di pinggir jalan ramai? Komen PRIVAT 👇\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#FasadRumah', '#RumahModern', '#RumahTropis', '#DesainRumah', '#FasadKayu', '#ArsitekTasikmalaya', '#Privasi', '#Rumah2Lantai'),
      tt='Rumah di pinggir jalan ramai tapi tetap privat 🌳 kuncinya fasad berlapis.\n🎵 jazz\n#fasadrumah #rumahmodern #desainrumah #arsitek #dagdesign',
      fb='Tinggal di pinggir jalan yang ramai tidak harus mengorbankan privasi.\n\nIMA House memakai fasad berlapis: kisi kayu di lantai atas, panel hitam berlubang sebagai pagar, dan teras dalam yang terbuka ke langit. Dari luar tampak rapi, dari dalam tetap terang dan lega.\n\nKonsultasi desain gratis tanpa ikatan: WhatsApp ' + WA + '\n' + AI + '\n#FasadRumah #RumahModern #DesainRumah #DAGStudioDesign',
      slots=[('facebook', 'reel', '2027-01-19 09:00', 'awareness'), ('tiktok', 'video', '2027-01-21 16:00', 'discovery'), ('instagram', 'reel', '2027-01-23 19:00', 'awareness')])

asset(id='ASSET-20270120-002', kind='carousel', pillar='education', name='Cara membaca gambar kerja: 6 simbol dasar',
      hook='Gambar kerja dari arsitek bikin bingung? Baca 6 simbol ini', cta='Komen GAMBAR', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Biar paham gambar kerja', title='6 Simbol Dasar di Denah Rumah', sub='Supaya kamu bisa ikut mengecek, bukan cuma percaya.', series='Edukasi', dark=True),
          dict(t='text', num='01', title='Skala 1:100', body='Artinya 1 cm di gambar sama dengan 100 cm (1 meter) di lapangan.'),
          dict(t='text', num='02', title='Garis tebal = dinding', body='Garis yang paling tebal di denah adalah dinding yang terpotong. Garis tipis biasanya perabot atau lantai.'),
          dict(t='text', num='03', title='Busur seperempat lingkaran', body='Menunjukkan arah buka daun pintu. Cek apakah pintu menabrak lemari atau saklar.'),
          dict(t='text', num='04', title='Garis putus-putus', body='Benda di atas bidang potong, misalnya teritis atap, balok, atau kabinet gantung.'),
          dict(t='text', num='05', title='Angka elevasi', body='Contoh +0.00 adalah patokan lantai. -0.05 berarti lebih rendah 5 cm, misalnya kamar mandi atau teras.'),
          dict(t='text', num='06', title='Kode kusen', body='Kode seperti P1 atau J1 merujuk ke tabel kusen: ukuran, bahan, dan jenis pintu atau jendela.', note='Kode dan simbol bisa sedikit berbeda antar studio. Selalu cek legenda di lembar gambar.'),
          dict(t='cta', title='Gambar kerja DAG dijelaskan sampai paham.', body='Termasuk ke tukang di lapangan.'),
      ],
      tt='6 simbol di denah rumah yang wajib kamu ngerti 📐 biar bisa ikut ngecek gambar arsitek.\n🎵 jazz\n#denahrumah #gambarkerja #arsitek #bangunrumah #tanyaarsitek',
      fb='Gambar kerja adalah bahasa antara arsitek, pemilik, dan tukang. Enam simbol dasar ini membantu Anda ikut mengecek:\n\n1. Skala 1:100: 1 cm di gambar = 1 m di lapangan.\n2. Garis tebal adalah dinding yang terpotong.\n3. Busur seperempat lingkaran menunjukkan arah buka pintu.\n4. Garis putus-putus adalah benda di atas bidang potong, seperti teritis atau balok.\n5. Angka elevasi seperti +0.00 adalah patokan tinggi lantai.\n6. Kode kusen seperti P1 atau J1 merujuk ke tabel kusen.\n\nSimbol bisa sedikit berbeda antar studio, jadi selalu cek legenda di lembar gambar.\n\nIngin dibantu membaca gambar rumah Anda? WhatsApp ' + WA + '\n#GambarKerja #DenahRumah #DesainRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-20 09:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-22 17:00', 'discovery')])

asset(id='ASSET-20270122-001', kind='story', pillar='engagement', name='Story: roster atau kisi kayu?',
      hook='Roster terakota atau kisi kayu?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='Untuk fasad rumahmu, pilih yang mana?', opts=[('A', 'gege_taman.png', 'Roster terakota'), ('B', 'ima_fasad.png', 'Kisi kayu')]),
              dict(t='cta', title='Dua-duanya bikin rumah lebih adem.', body='Kami bantu pilih yang cocok dengan arah matahari rumahmu.', dm='Balas DM: FASAD')],
      ig='Story 2 frame: A/B material fasad, mendukung reel GEGE & IMA.',
      slots=[('instagram', 'story', '2027-01-22 19:00', 'engagement')])

asset(id='ASSET-20270124-001', kind='story', pillar='engagement', name='Story: pernah ketemu red flag kontraktor?',
      hook='Pernah ketemu kontraktor red flag?', cta='Balas DM A/B', label='teks',
      frames=[dict(t='photo', img='gege_interior.png', kicker='Jujur-jujuran', title='Pernah ketemu kontraktor red flag?', body='A. Pernah, kapok\nB. Belum, jangan sampai', dm='Balas lewat DM: A atau B?'),
              dict(t='cta', title='RAB rinci, kontrak jelas, termin sesuai progres.', body='Begitu cara kami bekerja.', dm='Balas DM: KONSUL')],
      ig='Story 2 frame (IG & FB).',
      slots=[('instagram', 'story', '2027-01-24 19:00', 'engagement'), ('facebook', 'story', '2027-01-24 18:00', 'engagement')])

# ============================================================ MINGGU 5 (25–31 Jan)
asset(id='ASSET-20270125-001', kind='carousel', pillar='service_promotion', name='Kenapa desain dulu sebelum bangun',
      hook='Langsung bangun tanpa desain? Ini risikonya', cta='Komen DESAIN / WA', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Tanya Arsitek #4', title='Kenapa Harus Desain Dulu Sebelum Bangun?', sub='Biaya desain itu kecil dibanding biaya bongkar.', series='Edukasi'),
          dict(t='text', num='01', title='Lihat rumahnya sebelum ada', body='Denah, tampak, dan 3D membuat kamu bisa mengubah ukuran ruang atau fasad di atas kertas, bukan di lapangan.'),
          dict(t='text', num='02', title='RAB jadi akurat', body='Tanpa gambar, volume pekerjaan hanya kira-kira. Dengan gambar kerja, setiap item bisa dihitung.'),
          dict(t='text', num='03', title='Tukang punya acuan', body='Gambar kerja mengurangi salah tafsir di lapangan: ukuran, level lantai, posisi titik listrik dan pipa.'),
          dict(t='text', num='04', title='Hindari bongkar pasang', body='Perubahan setelah dicor atau diplester memakan biaya dan waktu dua kali.'),
          dict(t='text', num='05', kicker='Khusus di DAG', title='Diskon 50% biaya desain', body='Bila rumahmu dibangun bersama DAG, biaya desain mendapat diskon 50%.'),
          dict(t='cta', title='Mulai dari desain yang matang.', body='Kirim ukuran lahan & daftar ruang. Konsultasi awal gratis tanpa ikatan.'),
      ],
      ig='Langsung bangun tanpa desain? Ini risikonya 😬\n\nDesain bukan sekadar gambar cantik. Desain adalah peta kerja:\n\n1️⃣ Kamu bisa melihat rumahnya sebelum ada, dan mengubahnya di atas kertas\n2️⃣ RAB jadi akurat karena volume dihitung dari gambar\n3️⃣ Tukang punya acuan yang jelas\n4️⃣ Menghindari bongkar pasang yang memakan biaya dua kali\n\nDan khusus di DAG: biaya desain diskon 50% bila rumahmu dibangun bersama kami.\n\nKamu pernah lihat rumah yang dibongkar ulang karena salah ukur? Ceritakan di komentar 👇\nMulai desain rumahmu: WA ' + WA + ' (konsultasi awal gratis, tanpa ikatan)\n' + ig_tags('#DesainRumah', '#JasaArsitek', '#ArsitekTasikmalaya', '#BangunRumah', '#TanyaArsitek', '#GambarKerja', '#RABRumah', '#Renovasi'),
      tt='Bangun rumah tanpa desain? Siap-siap bongkar pasang 😬 slide 5 ada promonya.\nKomen DESAIN 👇\n🎵 jazz\n#desainrumah #jasaarsitek #bangunrumah #tanyaarsitek #arsitek',
      fb='Mengapa sebaiknya mendesain dulu sebelum membangun?\n\n1. Anda bisa melihat rumahnya sebelum dibangun dan mengubahnya di atas kertas.\n2. RAB menjadi akurat karena volume dihitung dari gambar.\n3. Tukang memiliki acuan yang jelas.\n4. Menghindari bongkar pasang yang memakan biaya dan waktu dua kali.\n\nKhusus di DAG Studio: biaya desain mendapat diskon 50% bila rumah Anda dibangun bersama kami.\n\nKonsultasi awal gratis tanpa ikatan: WhatsApp ' + WA + '\n#DesainRumah #JasaArsitek #BangunRumah #DAGStudioDesign',
      slots=[('instagram', 'carousel', '2027-01-25 14:00', 'conversion'), ('tiktok', 'photo_carousel', '2027-01-27 17:00', 'discovery'), ('facebook', 'album', '2027-01-29 10:00', 'conversion')])

asset(id='ASSET-20270125-002', kind='chat', pillar='education', name='TT chat: hal yang paling sering disesali setelah bangun rumah',
      hook='Hal yang paling sering disesali setelah rumah jadi', cta='Komen nomor', label='grafis teks (chat)',
      slides=[
          dict(t='chat', top='"Kak, nyesel deh..." Chat yang sering kami terima setelah rumah jadi', msgs=[('k', 'Kak, stop kontaknya kurang banyak, sekarang colokan di mana-mana.'), ('a', 'Ini yang paling sering. Titik listrik sebaiknya direncanakan per aktivitas sejak desain.')]),
          dict(t='chat', msgs=[('k', 'Dapurnya sempit, nggak ada tempat buat kulkas.'), ('a', 'Ukuran peralatan sebaiknya masuk ke desain dapur dari awal.'), ('k', 'Kamar mandi juga lembap terus.'), ('a', 'Butuh bukaan atau ventilasi yang cukup, jangan sampai tertutup total.')]),
          dict(t='chat', msgs=[('k', 'Terus nggak ada gudang, barang numpuk di ruang keluarga.'), ('a', 'Semua ini bisa dicegah di tahap desain, sebelum bata pertama dipasang.')], bottom='Kamu paling takut menyesal soal apa? Komen di bawah.'),
      ],
      tt='Hal yang paling sering disesali setelah rumah jadi 😩 nomor berapa yang kamu alami?\nKomen 👇\n🎵 jazz\n#bangunrumah #penyesalanbangunrumah #desainrumah #tanyaarsitek #arsitek',
      slots=[('tiktok', 'photo_carousel', '2027-01-25 17:00', 'discovery')])

asset(id='ASSET-20270126-001', kind='showcase', pillar='portfolio', name='Reel ZM House — interior',
      project='ZM House', hook='Di dalam ZM House,', hook_sub='setiap ruang dibuat untuk pulang.', label='render/visualisasi AI dari desain DAG',
      scenes=[('zm_foyer.jpg', 'Foyer', 'in', .5), ('zm_dapur.jpg', 'Dapur', 'pan_r', .5), ('zm_kamar.jpg', 'Kamar Tidur', 'out', .5), ('zm_kamarmandi.jpg', 'Kamar Mandi', 'pan_l', .5), ('zm_teras_belakang.jpg', 'Teras Belakang', 'in', .5)],
      cta='Komen ruang favorit / WA',
      ig='Di dalam ZM House, setiap ruang dibuat untuk pulang. 🏡\n\nFoyer yang menyambut, dapur yang hangat untuk berkumpul, kamar tidur yang tenang, kamar mandi yang bersih dan terang, lalu teras belakang untuk menutup hari.\n\nKami percaya interior yang baik bukan yang paling ramai, tapi yang membuat penghuninya betah berlama-lama.\n\nRuang mana yang paling ingin kamu punya? Komen di bawah 👇\nKonsultasi desain interior & bangun: WA ' + WA + ' (gratis, tanpa ikatan)\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#InteriorDesign', '#DesainInterior', '#InteriorRumah', '#DapurMinimalis', '#KamarTidur', '#KamarMandi', '#ArsitekTasikmalaya', '#RumahModern'),
      tt='Interior ZM House: dari foyer sampai teras belakang 🏡 ruang mana favoritmu?\n🎵 jazz\n#interiorrumah #desaininterior #rumahmodern #arsitek #dagdesign',
      fb='Interior yang baik bukan yang paling ramai, tetapi yang membuat penghuninya betah.\n\nDi ZM House, foyer menyambut dengan tenang, dapur menjadi tempat berkumpul, kamar tidur dibuat teduh, kamar mandi bersih dan terang, dan teras belakang menjadi tempat menutup hari.\n\nRuang mana yang paling ingin Anda miliki? Tulis di komentar.\nKonsultasi desain interior & bangun: WhatsApp ' + WA + '\n' + AI + '\n#DesainInterior #InteriorRumah #RumahModern #DAGStudioDesign',
      slots=[('instagram', 'reel', '2027-01-26 19:00', 'awareness'), ('facebook', 'reel', '2027-01-28 09:00', 'awareness'), ('tiktok', 'video', '2027-01-30 09:00', 'discovery')])

asset(id='ASSET-20270127-001', kind='carousel', pillar='education', name='Seri Detail #2 — 5 detail yang bikin rumah terlihat mahal',
      hook='5 detail kecil yang bikin rumah terlihat mahal', cta='Komen nomor', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Seri Detail #2', title='5 Detail yang Bikin Rumah Terlihat Mahal', sub='Bukan soal material termahal.', series='Interior', dark=True),
          dict(t='text', num='01', title='Lampu tersembunyi', body='LED di bawah kabinet, di balik plafon, atau di bawah island memberi cahaya lembut tanpa terlihat sumbernya.'),
          dict(t='text', num='02', title='Kabinet tanpa gagang', body='Pintu kabinet push-open atau dengan coakan membuat garis dapur dan lemari terlihat bersih.'),
          dict(t='text', num='03', title='Garis bayangan (shadow line)', body='Celah kecil antara plafon dan dinding, atau di bawah lemari, membuat bidang terlihat melayang dan rapi.'),
          dict(t='text', num='04', title='Material yang konsisten', body='Batasi 2 sampai 3 material utama. Terlalu banyak motif membuat ruang terasa ramai.'),
          dict(t='text', num='05', title='Saklar & stop kontak sejajar', body='Tinggi dan garisnya disamakan dengan elemen lain. Kecil, tapi mata langsung menangkap kerapiannya.'),
          dict(t='cta', title='Detail seperti ini dirancang, bukan ditambal.', body='Semua masuk ke gambar kerja sejak awal.'),
      ],
      ig='5 detail kecil yang bikin rumah terlihat mahal ✨\n\n1️⃣ Lampu tersembunyi\n2️⃣ Kabinet tanpa gagang\n3️⃣ Garis bayangan (shadow line)\n4️⃣ Material yang konsisten, cukup 2–3 utama\n5️⃣ Saklar & stop kontak yang sejajar\n\nRahasianya bukan material termahal, tapi detail yang direncanakan sejak gambar kerja.\n\nKamu paling suka detail nomor berapa? Komen 👇 Simpan untuk referensi renovasi.\nKonsultasi interior: WA ' + WA + ' (gratis, tanpa ikatan)\n' + ig_tags('#SeriDetail', '#DetailInterior', '#InteriorDesign', '#DesainInterior', '#RumahMewah', '#KitchenSet', '#ArsitekTasikmalaya', '#InteriorRumah'),
      tt='5 detail kecil yang bikin rumah kelihatan mahal ✨ (lanjutan Seri Detail #1)\nKamu suka nomor berapa? Komen 👇\n🎵 jazz\n#detailinterior #desaininterior #rumahmewah #arsitek #interiorrumah',
      fb='Rumah yang terlihat mahal tidak selalu memakai material termahal. Sering kali kuncinya ada pada detail:\n\n1. Lampu tersembunyi di bawah kabinet atau balik plafon.\n2. Kabinet tanpa gagang agar garisnya bersih.\n3. Garis bayangan antara plafon dan dinding.\n4. Material yang konsisten, cukup 2 sampai 3 jenis utama.\n5. Saklar dan stop kontak yang sejajar dan rapi.\n\nDetail seperti ini perlu direncanakan sejak gambar kerja, bukan ditambahkan belakangan.\n\nKonsultasi desain interior: WhatsApp ' + WA + '\n#DetailInterior #DesainInterior #InteriorRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-25 09:00', 'consideration'), ('instagram', 'carousel', '2027-01-27 12:00', 'consideration'), ('tiktok', 'photo_carousel', '2027-01-31 09:00', 'discovery')])

asset(id='ASSET-20270126-002', kind='edu', pillar='technology', name='Reel teknologi: begini cara DAG mendesain rumahmu',
      hook='Dari model 3D sampai RAB, begini cara kami bekerja.', cta='Komen PROSES / WA', label='motion graphic di atas render DAG (blur)',
      scenes=[
          dict(img='uchie_fasad.png', dur=3.2, kicker='Di balik layar DAG', title='Begini cara kami mendesain rumahmu.', y=620, size=94),
          dict(img='zm_aerial2.jpg', dur=3.8, big='01', title='Survei & kebutuhan', lines=['Ukur lahan, catat kebutuhan ruang & budget.'], blur=10),
          dict(img='ruko_koridor.png', dur=3.8, big='02', title='Model 3D BIM (Revit)', lines=['Satu model untuk denah, tampak, potongan, dan volume.']),
          dict(img='hsn_opsi3.png', dur=3.8, big='03', title='Render & visualisasi', lines=['Render D5 dan visualisasi AI supaya kamu bisa melihat suasananya.'], blur=10),
          dict(img='uchie_atap.png', dur=3.8, big='04', title='Gambar kerja & RAB', lines=['Volume dari model, jadi RAB lebih rinci dan bisa dicek.']),
          dict(img='zm_fasad_samping.jpg', dur=3.8, big='05', title='Pantau lewat Client Hub', lines=['Kalkulator estimasi & informasi proyek dalam satu halaman.'], blur=10),
          dict(img='kopi_indoor.png', dur=3.4, kicker='Mulai sekarang', title='Konsultasi awal gratis, tanpa ikatan.', lines=['WA 0852 2089 0007'], blur=10),
      ],
      ig='Dari model 3D sampai RAB, begini cara kami mendesain rumahmu 💻\n\n1. Survei lahan & catat kebutuhan\n2. Model 3D BIM di Revit: satu model untuk denah, tampak, potongan, dan volume\n3. Render D5 + visualisasi AI supaya kamu bisa merasakan suasananya\n4. Gambar kerja & RAB yang volumenya dihitung dari model\n5. Client Hub: kalkulator estimasi & info proyek dalam satu halaman\n\nTeknologi dipakai supaya keputusanmu lebih yakin, bukan sekadar gambar cantik.\n\nCoba kalkulatornya: ' + CH + '\nKonsultasi awal gratis: WA ' + WA + '\n\nLatar: render desain DAG Studio. Visualisasi AI diberi label.\n' + JAZZ + '\n' + ig_tags('#BIM', '#Revit', '#D5Render', '#ArsitekturDigital', '#JasaArsitek', '#DesainRumah', '#ArsitekTasikmalaya', '#AIArchitecture'),
      tt='Begini cara arsitek mendesain rumahmu di 2027 💻 dari Revit, render, sampai RAB.\nKomen PROSES 👇\n🎵 jazz\n#arsitek #revit #bim #desainrumah #dagdesign',
      fb='Bagaimana DAG Studio mendesain rumah Anda?\n\n1. Survei lahan dan mencatat kebutuhan ruang serta budget.\n2. Model 3D BIM di Revit sebagai satu sumber untuk denah, tampak, potongan, dan volume pekerjaan.\n3. Render D5 dan visualisasi AI agar Anda bisa merasakan suasana rumah sebelum dibangun.\n4. Gambar kerja dan RAB yang volumenya dihitung dari model.\n5. Client Hub: kalkulator estimasi dan informasi proyek dalam satu halaman.\n\nCoba kalkulatornya di ' + CH + '\nKonsultasi awal gratis: WhatsApp ' + WA + '\n#JasaArsitek #BIM #DesainRumah #DAGStudioDesign',
      slots=[('tiktok', 'video', '2027-01-26 16:00', 'discovery'), ('instagram', 'reel', '2027-01-28 19:00', 'consideration'), ('facebook', 'reel', '2027-01-30 09:00', 'consideration')])

asset(id='ASSET-20270126-003', kind='showcase', pillar='portfolio', name='Reel ruang usaha — Uchie Parfume & kantor',
      project='Proyek Komersial DAG', hook='Ruang usaha yang mudah diingat', hook_sub='sejak pertama dilihat.', label='render/visualisasi AI dari desain DAG',
      scenes=[('uchie_fasad.png', 'Toko', 'in', .5), ('uchie_atap.png', 'Detail Atap', 'pan_r', .5), ('ruko_koridor.png', 'Koridor Kantor', 'out', .5)],
      cta='Komen USAHA / WA',
      ig='Ruang usaha yang mudah diingat sejak pertama dilihat. 🛍️\n\nUntuk Uchie Parfume, warna brand dibawa langsung ke bangunan: biru tegas dengan papan nama kuning yang terbaca dari jauh, kanopi untuk pengunjung, dan atap dengan ventilasi supaya ruang dalam tidak pengap. Di proyek kantor, kami memilih palet hangat dengan kaca berbingkai kayu agar ruang kerja terasa terbuka.\n\nBisnismu butuh tempat baru tahun ini? Komen USAHA 👇\nKonsultasi gratis tanpa ikatan: WA ' + WA + '\n\n' + AI + '\n' + JAZZ + '\n' + ig_tags('#DesainToko', '#DesainRuko', '#Branding', '#RetailDesign', '#DesainKantor', '#ArsitekTasikmalaya', '#TempatUsaha', '#UMKM'),
      tt='Toko yang langsung kelihatan dari jauh 🛍️ warna brand dibawa ke bangunan.\nKomen USAHA 👇\n🎵 jazz\n#desaintoko #ruko #umkm #arsitek #dagdesign',
      fb='Bangunan usaha adalah papan reklame terbesar sebuah bisnis.\n\nUntuk Uchie Parfume, warna brand dibawa langsung ke bangunan: biru tegas dengan papan nama kuning yang terbaca dari jauh, kanopi untuk pengunjung, dan atap berventilasi agar ruang dalam tetap nyaman.\n\nMerencanakan toko, ruko, atau kantor tahun ini? Konsultasi gratis: WhatsApp ' + WA + '\n' + AI + '\n#DesainToko #TempatUsaha #UMKM #DAGStudioDesign',
      slots=[('facebook', 'reel', '2027-01-26 09:00', 'awareness'), ('tiktok', 'video', '2027-01-28 16:00', 'discovery'), ('instagram', 'reel', '2027-01-30 19:00', 'awareness')])

asset(id='ASSET-20270127-002', kind='carousel', pillar='service_promotion', name='4 langkah konsultasi dengan DAG',
      hook='Mau konsultasi ke arsitek tapi bingung mulai dari mana?', cta='WA / Client Hub', label='grafis teks',
      slides=[
          dict(t='tcover', kicker='Cara mulai', title='4 Langkah Konsultasi dengan DAG Studio', sub='Mudah, jelas, tanpa ikatan di awal.', series='Layanan'),
          dict(t='text', num='01', title='Chat WhatsApp', body='Kirim ukuran lahan, lokasi kota, dan daftar ruang yang diinginkan ke 0852 2089 0007.'),
          dict(t='text', num='02', title='Coba kalkulator estimasi', body='Di Client Hub kamu bisa mengira-ngira biaya bangun sendiri: dagstudioarchi-cmd.github.io/dagclienthub'),
          dict(t='text', num='03', title='Survei & diskusi kebutuhan', body='Tim kami melihat lahan dan membahas kebutuhan serta budget bersama kamu.'),
          dict(t='text', num='04', title='Desain, RAB, lalu bangun', body='Konsep, 3D, gambar kerja, dan RAB. Bila dibangun bersama DAG, biaya desain diskon 50%.'),
          dict(t='cta', title='Langkah pertama cukup satu chat.', body='Konsultasi awal gratis, tanpa ikatan.'),
      ],
      tt='Mau konsultasi ke arsitek tapi malu/bingung mulai dari mana? Cuma 4 langkah 😊\nKomen MULAI 👇\n🎵 jazz\n#jasaarsitek #konsultasiarsitek #bangunrumah #desainrumah #dagdesign',
      fb='Banyak yang ragu menghubungi arsitek karena merasa "baru tanya-tanya". Padahal di DAG Studio, langkahnya sederhana:\n\n1. Chat WhatsApp ' + WA + ': kirim ukuran lahan, kota, dan daftar ruang.\n2. Coba kalkulator estimasi di Client Hub: ' + CH + '\n3. Survei dan diskusi kebutuhan serta budget.\n4. Desain, RAB, lalu bangun. Bila dibangun bersama DAG, biaya desain diskon 50%.\n\nKonsultasi awal gratis, tanpa ikatan. Langkah pertama cukup satu chat.\n#JasaArsitek #KonsultasiArsitek #DesainRumah #DAGStudioDesign',
      slots=[('facebook', 'album', '2027-01-27 09:00', 'conversion'), ('tiktok', 'photo_carousel', '2027-01-29 17:00', 'conversion')])

asset(id='ASSET-20270129-001', kind='story', pillar='engagement', name='Story: dapur atau kamar tidur?',
      hook='Ruang mana yang paling penting buatmu?', cta='Balas DM A/B', label='render + teks',
      frames=[dict(t='ab', q='Kalau budget terbatas, prioritasmu?', opts=[('A', 'zm_dapur.jpg', 'Dapur yang lega'), ('B', 'zm_kamar.jpg', 'Kamar yang tenang')]),
              dict(t='cta', title='Prioritas yang jelas bikin budget lebih efisien.', body='Kami bantu atur dari tahap desain.', dm='Balas DM: PRIORITAS')],
      ig='Story 2 frame: A/B prioritas ruang, mendukung reel interior ZM.',
      slots=[('instagram', 'story', '2027-01-29 19:00', 'engagement')])

asset(id='ASSET-20270131-001', kind='story', pillar='service_promotion', name='Story: rekap Januari + ajakan konsultasi Februari',
      hook='Satu bulan, banyak pertanyaan terjawab', cta='DM KONSUL', label='teks',
      frames=[dict(t='photo', img='zm_kamarmandi.jpg', kicker='Rekap Januari', title='Budget, 1 vs 2 lantai, RAB, kontraktor: sudah kami bahas.', body='Topik apa yang mau kamu bahas di Februari?', dm='Balas lewat DM: topikmu'),
              dict(t='cta', title='Siap mulai rumahmu di Februari?', body='Kirim ukuran lahan & daftar ruang.', dm='Balas DM: KONSUL')],
      ig='Story 2 frame (IG & FB): rekap bulan + kumpulkan topik Tanya Arsitek berikutnya.',
      slots=[('instagram', 'story', '2027-01-31 19:00', 'engagement'), ('facebook', 'story', '2027-01-31 18:00', 'engagement')])


# ============================================================ util
def check():
    import collections
    seen = collections.defaultdict(list)
    for a in A:
        days = [s[2][:10] for s in a.get('slots', [])]
        if len(days) != len(set(days)) and a['kind'] != 'story':
            print('!! hari ganda', a['id'], days)
        for src in [x[0] for x in a.get('scenes', []) if isinstance(x, tuple)] + [s.get('img') for s in a.get('slides', []) if s.get('img')]:
            seen[src].append(a['id'])
    for k, v in seen.items():
        if len(set(v)) > 1:
            print('!! render dipakai >1 aset utama:', k, v)


def build(img_dir, out_dir, flt=None):
    import konten_lib as K
    img_dir, out_dir = Path(img_dir), Path(out_dir)
    for a in A:
        if flt and flt not in a['id'] and flt != a['kind']:
            continue
        d = out_dir / a['id']
        k = a['kind']
        if k in ('carousel', 'chat'):
            slides = [dict(s, img=str(img_dir / s['img'])) if s.get('img') else s for s in a['slides']]
            if k == 'chat':
                K.carousel(slides, d, a['id'], 1080, 1350)
            else:
                K.carousel(slides, d, a['id'])
        elif k == 'story':
            for i, f in enumerate(a['frames'], 1):
                f = dict(f)
                if f.get('img'):
                    f['img'] = str(img_dir / f['img'])
                if f.get('opts'):
                    f['opts'] = [(l, str(img_dir / p), c) for l, p, c in f['opts']]
                K.story(f, d / f"{a['id']}_story{i}.jpg")
        elif k == 'showcase':
            d.mkdir(parents=True, exist_ok=True)
            sc = [(str(img_dir / p), r, m, fx) for p, r, m, fx in a['scenes']]
            K.showcase(sc, d / f"{a['id']}.mp4", a['project'], a['hook'], a.get('hook_sub'))
        elif k == 'edu':
            d.mkdir(parents=True, exist_ok=True)
            sc = [dict(s, img=str(img_dir / s['img'])) for s in a['scenes']]
            K.edu_reel(sc, d / f"{a['id']}.mp4")
        print('ok', a['id'], flush=True)


PCODE = {'instagram': 'IG', 'tiktok': 'TT', 'facebook': 'FB'}


def rows(ids_file=None, existing_ids=()):
    """Baris Queue A–P (status selalu 'pending'). ids_file: baris '<nama file> <drive id>'."""
    media = {}
    if ids_file:
        for ln in Path(ids_file).read_text().split('\n'):
            if ln.strip():
                f, i = ln.split()
                media.setdefault(f[:-4] if f.endswith('.mp4') else f.rsplit('_', 1)[0], []).append((f, i))
    used = set(existing_ids)
    out = []
    for a in A:
        for plat, fmt, when, goal in a.get('slots', []):
            cid = 'DAG-%s-%s' % (a['id'][6:14], a['id'][15:18]) + '-' + PCODE[plat]
            n = 2
            base = cid
            while cid in used:
                cid = base + str(n); n += 1
            used.add(cid)
            cap = a.get({'instagram': 'ig', 'tiktok': 'tt', 'facebook': 'fb'}[plat]) or a.get('ig') or a.get('fb') or a.get('tt', '')
            if a['kind'] == 'existing':
                m = a['media']
            else:
                m = ','.join(i for f, i in sorted(media.get(a['id'], []))) or 'MENUNGGU_UPLOAD'
            note = 'draft Jan 2027 — tunggu review Pak Geni'
            if fmt in ('reel', 'video') or a['kind'] in ('showcase', 'edu'):
                note += '; tambahkan jazz dari library app saat upload'
            if 'AI' in a.get('label', '') or 'render' in a.get('label', ''):
                note += '; aktifkan label AI'
            if fmt == 'story':
                note += '; tanpa stiker, ajakan balas DM'
            out.append([cid, a['id'], plat, fmt, a['pillar'], goal, when, 'Asia/Jakarta', a['name'],
                        a.get('hook', ''), a.get('cta', ''), cap, m, a.get('label', ''), 'pending', note])
    out.sort(key=lambda r: r[6])
    return out


if __name__ == '__main__':
    check()
    if len(sys.argv) > 3 and sys.argv[3] == 'build':
        build(sys.argv[1], sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else None)
    elif len(sys.argv) > 3 and sys.argv[3] == 'rows':
        ex = sys.argv[5].split(',') if len(sys.argv) > 5 else ()
        print(json.dumps(rows(sys.argv[4] if len(sys.argv) > 4 else None, ex), ensure_ascii=False))
