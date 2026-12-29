# 5. Menggunakan UI

1. Status Knowledge Base: di bagian atas tampil
   `Status KB: berhasil dimuat dari file eksternal: D:\eas-matdis-fol-damkar\prolog_kb.pl`
   Aplikasi memuat KB dengan `prolog.consult('prolog_kb.pl')` dari folder yang sama
   dengan file aplikasi.
2. Uji Inferensi: ada 8 panel query wajib (Q1 sampai Q8) yang dapat dibuka satu per satu:
   - Q1: akses_terhambat(E)               -> E = e12; E = e14
   - Q2: ruas_ditutup(E)                  -> E = e14
   - Q3: butuh_rute_alternatif(R)         -> R = rute_utama
   - Q4: rute_kandidat_alternatif(A)      -> A = rute_selatan
   - Q5: akses_tertutup(X, Y)             -> X = relokasi_pasar_johar, Y = jalan_barito
   - Q6: respons_terhambat(X, Y)          -> X = armada_damkar, Y = relokasi_pasar_johar
   - Q7: butuh_rute_dinamis(X, Y)         -> X = armada_damkar, Y = e14
   - Q8: prioritas_pembukaan_koridor(Y)   -> Y = jalan_barito
3. Basis Pengetahuan: menampilkan ringkasan rules dan isi prolog_kb.pl.
4. Uji Query Kustom: masukkan query Prolog, misalnya `ruas_ditutup(E).`, lalu klik
   JALANKAN QUERY KUSTOM.

Arti status hasil:
- VALID: query terbukti dan menghasilkan minimal satu solusi; binding variabel ditampilkan.
- TIDAK VALID: query benar secara sintaks tetapi tidak menghasilkan solusi.
- ERROR: query gagal dieksekusi (sintaks salah, predikat tidak dikenal, atau KB gagal dimuat).
  Contoh: query kosong atau `akses_terhambat(E` tanpa tanda kurung tutup.

Contoh yang sudah diuji di UI:
- Input: ruas_ditutup(E).
  Status: VALID. Binding: E = e14.

## Arti Variabel pada Query

E, R, A, X, Y adalah nama variabel Prolog (identifier huruf kapital). Hurufnya
tidak punya arti khusus; maknanya ditentukan oleh posisi di predikat dan oleh
facts yang cocok di Knowledge Base.

- E: kode ruas jalan yang dikenal KB (e12, e13, e14).
- R: nama rute (rute_utama, rute_selatan).
- A: nama rute kandidat alternatif.
- X, Y: entitas yang perannya tergantung predikat:
  - akses_tertutup(X, Y): X area/lokasi, Y ruas jalan.
  - respons_terhambat(X, Y): X armada, Y area/lokasi.
  - butuh_rute_dinamis(X, Y): X armada, Y ruas jalan.
  - prioritas_pembukaan_koridor(Y): Y ruas jalan yang diprioritaskan.

Nilai konkret yang ditemukan untuk tiap variabel disebut binding.
Jika query dijalankan tanpa variabel (misalnya ruas_ditutup(e14).), aplikasi
menampilkan: (tanpa binding variabel - proposisi terbukti benar).

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Menjalankan Aplikasi](04-menjalankan-aplikasi.md) | [Berikutnya: Contoh Query Kustom](06-contoh-query-custom.md)
