# Daftar Isi Tutorial

Tutorial menjalankan aplikasi Sistem Inferensi Kebijakan FOL (Tugas Besar EAS Matematika
Diskrit - Armada Pemadam Kebakaran, Relokasi Pasar Johar).

Repository: https://github.com/ball-droid/eas-matdis-fol-damkar

Lokasi clone di mesin ini: D:\eas-matdis-fol-damkar

Status verifikasi pada 29 Desember 2026:
- SWI-Prolog 10.0.2 for x64-win64 terpasang.
- Python 3.14.9 di venv proyek (README diuji dengan 3.14.6).
- pyswip 0.3.3, streamlit 1.69.0, pytest 9.2.0 terpasang dari requirements.txt.
- pytest tests/test_kb.py: 18 passed.
- streamlit run app_inferensi_kebijakan.py: berjalan di http://localhost:8501, HTTP 200.
- Query kustom ruas_ditutup(E). di UI: VALID, E = e14.

## Daftar Kelompok

1. [Konteks Singkat](01-konteks.md)
   Isi Knowledge Base, rantai inferensi P -> Q -> R -> S, batasan utama.

2. [Prasyarat](02-prasyarat.md)
   SWI-Prolog, Python, internet, OS.

3. [Instalasi](03-instalasi.md)
   Clone ke folder tertentu, virtual environment, install dependensi.

4. [Menjalankan Aplikasi](04-menjalankan-aplikasi.md)
   Perintah streamlit run, port, mode headless.

5. [Menggunakan UI](05-menggunakan-ui.md)
   Status KB, 8 query wajib, basis pengetahuan, query kustom, arti status, arti variabel.

6. [Contoh Query Kustom](06-contoh-query-custom.md)
   Contoh VALID, banyak solusi, tanpa variabel, konjungsi, TIDAK VALID, ERROR, dan tips.

7. [Pengujian Otomatis](07-pengujian.md)
   Perintah pytest dan cakupan 18 test.

8. [Troubleshooting](08-troubleshooting.md)
   Kesalahan umum dan solusinya.

9. [Struktur Folder dan Batasan Sistem](09-struktur-dan-batasan.md)
   Struktur proyek dan batasan model.

Lokasi tutorial: D:\eas-matdis-fol-damkar\docs\tutorial\
