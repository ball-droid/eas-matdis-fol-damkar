# 1. Konteks Singkat

Aplikasi ini adalah antarmuka Streamlit untuk menjalankan inferensi pada Knowledge Base
Prolog hasil kompilasi FOL. Topiknya hambatan akses dan optimasi rute dinamis armada
pemadam kebakaran pada kasus kebakaran Area Relokasi Pasar Johar.

Isi Knowledge Base (prolog_kb.pl):
- 25 facts (15 facts topologi rute, 10 facts relasional/terstruktur).
- 8 rules, R1 sampai R8, semuanya memakai variabel.
- 24 nama predikat (16 predikat dasar, 8 predikat turunan), 15 di antaranya beraritas > 1.

Rantai inferensi utama:
- P: akses_terhambat(e14)
- Q: ruas_ditutup(e14)                      (R2)
- R: butuh_rute_alternatif(rute_utama)      (R3)
- S: rute_kandidat_alternatif(rute_selatan) (R4)

Sistem tidak menjalankan algoritma shortest path dan tidak membuktikan rute tercepat atau
teraman. Rute selatan hanya teridentifikasi sebagai kandidat lewat relasi alternatif_dari/2.

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Berikutnya: Prasyarat](02-prasyarat.md)
