# 7. Menjalankan Pengujian Otomatis

Dari folder proyek:

    python -m pytest tests/test_kb.py -v

Hasil yang diharapkan (aktual di mesin ini): 18 passed.
Test mencakup 8 query wajib, 4 langkah rantai inferensi (P, Q, R, S), 3 negative test,
1 pengecekan struktur KB, dan 2 pengecekan perilaku aplikasi (literal consult KB dan
status hasil query).

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Contoh Query Kustom](06-contoh-query-custom.md) | [Berikutnya: Troubleshooting](08-troubleshooting.md)
