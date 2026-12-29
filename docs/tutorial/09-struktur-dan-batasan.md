# 9. Struktur Folder Proyek dan Batasan Sistem

## 9.1 Struktur Folder Proyek

    eas-matdis-fol-damkar/
    |-- .streamlit/config.toml
    |-- README.md
    |-- README_VIDEO_LINK.txt
    |-- requirements.txt
    |-- prolog_kb.pl
    |-- app_inferensi_kebijakan.py
    |-- tests/test_kb.py
    |-- evidence/                  (screenshot bukti)
    |-- docs/
    |   |-- architecture.md
    |   |-- catatan_pengujian.md
    |   |-- data-provenance.md
    |   |-- decision-log.md
    |   |-- matriks_konsistensi.md
    |   |-- setup.md
    |   |-- testing.md
    |   |-- tutorial/
    |       |-- 00-daftar-isi.md
    |       |-- 01-konteks.md
    |       |-- 02-prasyarat.md
    |       |-- 03-instalasi.md
    |       |-- 04-menjalankan-aplikasi.md
    |       |-- 05-menggunakan-ui.md
    |       |-- 06-contoh-query-custom.md
    |       |-- 07-pengujian.md
    |       |-- 08-troubleshooting.md
    |       |-- 09-struktur-dan-batasan.md

File Laporan_Akhir dan Presentasi_EAS tidak di-commit ke repository.

## 9.2 Batasan Sistem

- Model deterministik terhadap facts yang dimasukkan; Prolog tidak memverifikasi
  kebenaran data lapangan.
- Kategori kualitatif (lama, sempit, rendah) tidak menyimpan nilai numerik.
- FOL dasar tidak memiliki dimensi waktu dan koordinat spasial.
- Kandidat rute alternatif bukan bukti rute tercepat atau teraman.
- Negasi `\+` tidak digunakan dalam pembuktian CNF utama karena tidak selalu sama
  dengan negasi klasik FOL.

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Troubleshooting](08-troubleshooting.md)
