# 6. Contoh Query untuk Uji Query Kustom

Bagian "Uji Query Kustom" menerima satu query Prolog. Tanda titik di akhir
boleh ditulis atau tidak; aplikasi membuang tanda titik sebelum eksekusi.
Semua contoh di bawah sudah dijalankan dan hasilnya dicatat apa adanya.

## 6.1 VALID dengan binding satu solusi

1. Input: ruas_ditutup(E).
   Status: VALID.
   Binding: E = e14

2. Input: dipadati_kerumunan(E).
   Status: VALID.
   Binding:
   1. E = e12
   2. E = e14

3. Input: alternatif_dari(A, R).
   Status: VALID.
   Binding: A = rute_selatan, R = rute_utama

4. Input: akses_tertutup(X, Y).
   Status: VALID.
   Binding: X = relokasi_pasar_johar, Y = jalan_barito

## 6.2 VALID dengan banyak solusi

1. Input: ruas_jalan(E).
   Status: VALID.
   Binding:
   1. E = e12
   2. E = e13
   3. E = e14

2. Input: melewati(rute_selatan, J).
   Status: VALID.
   Binding:
   1. J = jl_haryono
   2. J = jl_bugangan
   3. J = jl_tirtoyoso

3. Input: melewati(rute_utama, E).
   Status: VALID.
   Binding:
   1. E = e12
   2. E = e13
   3. E = e14

## 6.3 VALID tanpa variabel (proposisi)

1. Input: ruas_ditutup(e14).
   Status: VALID.
   Binding: (tanpa binding variabel - proposisi terbukti benar)

2. Input: ruas_ditutup(e14)
   Status: VALID.
   Binding: (tanpa binding variabel - proposisi terbukti benar)

## 6.4 VALID dengan konjungsi (AND)

1. Input: ruas_ditutup(E), butuh_rute_alternatif(R).
   Status: VALID.
   Binding: E = e14, R = rute_utama

2. Input: prioritas_pembukaan_koridor(Y), akses_tertutup(X, Y).
   Status: VALID.
   Binding: Y = jalan_barito, X = relokasi_pasar_johar

3. Input: akses_terhambat(E), \+ ruas_ditutup(E).
   Status: VALID.
   Binding: E = e12
   Catatan: \+ adalah negasi sebagai kegagalan (negation as failure).
   KB utama tidak memakai \+ dalam pembuktian CNF, tetapi query kustom
   tetap bisa memakainya.

## 6.5 TIDAK VALID (sintaks benar, tidak ada solusi)

1. Input: ruas_ditutup(e12).
   Status: TIDAK VALID.
   Pesan: Query valid secara sintaks, tetapi tidak ada solusi yang dapat
   dibuktikan dari KB.

2. Input: akses_terhambat(e13).
   Status: TIDAK VALID.

3. Input: rute_kandidat_alternatif(rute_utama).
   Status: TIDAK VALID.
   Alasan: rute_utama bukan kandidat alternatif; kandidatnya rute_selatan.

## 6.6 ERROR (query gagal dieksekusi)

1. Input: predikat_tidak_ada(X).
   Status: ERROR.
   Pesan: PrologError: Caused by: 'predikat_tidak_ada(X)'. Returned:
   'error(existence_error(procedure, /(predikat_tidak_ada, 1)),
   context(/(pyrun, 2), _110))'.
   Catatan: nama variabel internal (_110) dapat berbeda pada setiap eksekusi.

2. Input: akses_terhambat(E
   Status: ERROR.
   Pesan: PrologError: Caused by: 'akses_terhambat(E'. Returned:
   'error(syntax_error(operator_expected), string(b'akses_terhambat(E . ', 17))'.

3. Input: (kosong, lalu klik JALANKAN QUERY KUSTOM)
   Status: ERROR.
   Pesan: Query kosong. Masukkan query Prolog, misalnya akses_terhambat(E).

## 6.7 Tips Menyusun Query Kustom

- Gunakan nama predikat dan atom persis seperti di prolog_kb.pl
  (huruf kecil, tanpa spasi).
- Awali nama variabel dengan huruf kapital (E, R, A, X, Y, atau nama lain).
- Argumen dipisah koma di dalam tanda kurung, contoh: akses_tertutup(X, Y).
- Akhiri dengan titik (opsional di aplikasi ini).
- Untuk menggabungkan beberapa kondisi, pisahkan dengan koma (AND),
  contoh: ruas_ditutup(E), butuh_rute_alternatif(R).

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Menggunakan UI](05-menggunakan-ui.md) | [Berikutnya: Pengujian](07-pengujian.md)
