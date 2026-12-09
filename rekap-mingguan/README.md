# Rekap Mingguan Belanja vs Progres (DAG Budget Inventor)

Pasang (±5 menit):
1. Buka Apps Script project **DAG BUDGET CONTROL v2** → tambah file baru `RekapMingguan.gs` → tempel isi file ini. Code.gs tidak diubah.
2. Jalankan fungsi `setupRekap` sekali (setujui izin Sheet + Gmail). Ini membuat tab `Anggaran`, tab `RekapMingguan`, dan jadwal otomatis tiap Senin 07:00 WIB.
3. Isi tab `Anggaran`: anggaran material, anggaran upah, dan progres lapangan (%) tiap proyek. Update kolom progres tiap akhir minggu (Minggu/Senin pagi sebelum 07:00).
4. Uji: jalankan `rekapManual("2026-11-30")` (isi dengan tanggal Senin minggu yang ingin dihitung).

Nama proyek di tab Anggaran harus sama dengan yang dipakai di Nota/Absensi/Borongan (huruf besar-kecil dan spasi ganda diabaikan).

Status: HIJAU selisih ≤10 poin · KUNING 10–20 · MERAH >20 atau melebihi anggaran · CEK DATA progres jauh di atas belanja (nota belum masuk?) · PROGRES BELUM DIISI · BELUM ADA ANGGARAN.
Ambang diubah di `RK.TOLERANSI_*` bagian atas file.
