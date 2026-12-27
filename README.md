# Sistem Inferensi Kebijakan FOL: Hambatan Akses Armada Pemadam Kebakaran (Relokasi Pasar Johar)

Proyek Tugas Besar EAS Matematika Diskrit. Knowledge Base Prolog berisi 25 facts dan 8 rules untuk memodelkan hambatan akses armada pemadam kebakaran pada kasus kebakaran Area Relokasi Pasar Johar, dengan antarmuka pengujian Streamlit melalui PySwip.

URL repository: https://github.com/ball-droid/eas-matdis-fol-damkar (private)

## Deskripsi

KB memodelkan hubungan kausal antara kondisi ruas jalan, kerumunan warga, parkir liar, penguraian massa, ruang manuver, navigasi statis, dan rerouting yang tidak otomatis. Sistem menyimpulkan:

- akses ruas terhambat dan ruas ditutup;
- rute yang membutuhkan rute alternatif dan kandidat rute alternatif;
- akses area pasar tertutup dan respons armada terhambat;
- kebutuhan rute dinamis;
- prioritas pembukaan koridor.

Sistem TIDAK menjalankan algoritma shortest path dan TIDAK membuktikan rute tercepat atau teraman. Rute selatan hanya teridentifikasi sebagai kandidat berdasarkan relasi `alternatif_dari/2`.

## Isi Knowledge Base

- 24 nama predikat (16 predikat dasar + 8 predikat turunan), 15 di antaranya beraritas > 1.
- 25 facts: 15 facts topologi rute dari kode ETS dan 10 facts relasional/terstruktur dari Modul 7.
- 8 rules (R1-R8) menggunakan variabel.
- Rantai inferensi tiga langkah: P `akses_terhambat(e14)` -> Q `ruas_ditutup(e14)` -> R `butuh_rute_alternatif(rute_utama)` -> S `rute_kandidat_alternatif(rute_selatan)`.

| Kode | Predikat | Dasar |
|---|---|---|
| R1 | `akses_terhambat/1` | ruas jalan dipadati kerumunan |
| R2 | `ruas_ditutup/1` | akses terhambat dan tidak dapat dilalui |
| R3 | `butuh_rute_alternatif/1` | rute melewati ruas tertutup |
| R4 | `rute_kandidat_alternatif/1` | ada relasi `alternatif_dari` dari rute yang butuh alternatif |
| R5 | `akses_tertutup/2` | kerumunan warga, parkir liar menumpuk, akses sempit |
| R6 | `respons_terhambat/2` | ruang manuver terbatas dan penguraian massa lama |
| R7 | `butuh_rute_dinamis/2` | navigasi statis dan rerouting tidak otomatis |
| R8 | `prioritas_pembukaan_koridor/1` | akses tertutup dan ruang manuver terbatas |

## Delapan query wajib dan binding aktual

| No. | Query | Status | Binding aktual |
|---|---|---|---|
| 1 | `akses_terhambat(E)` | VALID | E = e12; E = e14 |
| 2 | `ruas_ditutup(E)` | VALID | E = e14 |
| 3 | `butuh_rute_alternatif(R)` | VALID | R = rute_utama |
| 4 | `rute_kandidat_alternatif(A)` | VALID | A = rute_selatan |
| 5 | `akses_tertutup(X, Y)` | VALID | X = relokasi_pasar_johar; Y = jalan_barito |
| 6 | `respons_terhambat(X, Y)` | VALID | X = armada_damkar; Y = relokasi_pasar_johar |
| 7 | `butuh_rute_dinamis(X, Y)` | VALID | X = armada_damkar; Y = e14 |
| 8 | `prioritas_pembukaan_koridor(Y)` | VALID | Y = jalan_barito |

Query kustom yang diuji: `ruas_ditutup(e14).` (VALID, tanpa binding), `ruas_ditutup(e12)` (TIDAK VALID), dan `akses_terhambat(E` (ERROR).

## Prasyarat

- Windows 10/11 atau Linux.
- Python 3.14.6 (versi yang diuji).
- SWI-Prolog 10.0.2 for x64-win64 terpasang dan `swipl` tersedia di PATH. Unduh dari https://www.swi-prolog.org/download/.
- Akses internet tidak diperlukan saat aplikasi berjalan.

## Instalasi

Jalankan dari folder yang memuat file proyek:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Di Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Verifikasi SWI-Prolog:

```bash
swipl --version
```

## Menjalankan aplikasi

Dari folder `submission/`:

```bash
streamlit run app_inferensi_kebijakan.py
```

Lalu buka http://localhost:8501. Aplikasi memuat `prolog_kb.pl` melalui `prolog.consult('prolog_kb.pl')` dan menampilkan status pemuatan KB, ringkasan 8 rules, 8 tombol uji inferensi, serta satu input query kustom.

Status hasil:

- `VALID`: query berhasil dieksekusi dan menghasilkan minimal satu solusi; binding variabel ditampilkan.
- `TIDAK VALID`: query benar secara sintaks tetapi tidak menghasilkan solusi.
- `ERROR`: query gagal dieksekusi (sintaks salah, predikat tidak dikenal, atau KB gagal dimuat).

## Menjalankan pengujian

Dari folder `submission/`:

```bash
python -m pytest tests/test_kb.py -v
```

Hasil aktual: 18 passed. Lihat `docs/catatan_pengujian.md` untuk output lengkap.

## Struktur folder

```text
submission/
├── .gitignore
├── .streamlit/
│   └── config.toml
├── README.md
├── README_VIDEO_LINK.txt
├── requirements.txt
├── prolog_kb.pl
├── app_inferensi_kebijakan.py
├── tests/
│   └── test_kb.py
├── evidence/
│   ├── kb_status.png
│   ├── query_01.png ... query_08.png
│   ├── rules_summary.png
│   ├── custom_valid.png
│   ├── custom_tidak_valid.png
│   └── custom_error.png
├── docs/
│   ├── catatan_pengujian.md
│   ├── matriks_konsistensi.md
│   ├── setup.md
│   ├── architecture.md
│   ├── testing.md
│   ├── data-provenance.md
│   └── decision-log.md
├── Laporan_Akhir.docx        (deliverable akademik, tidak di-commit)
├── Laporan_Akhir.pdf         (deliverable akademik, tidak di-commit)
├── Presentasi_EAS.pptx      (deliverable akademik, tidak di-commit)
└── Presentasi_EAS.pdf        (deliverable akademik, tidak di-commit)
```

## Data yang masih perlu diisi sebelum pengumpulan

Data berikut belum tersedia dari dokumen sumber dan belum dikarang:

- Nama lengkap dan NIM anggota kelompok selain Muhammad Iqbal (251524057) pada sampul, daftar anggota, dan tabel pembagian tugas laporan.
- Nama dosen pengampu pada sampul laporan.
- URL video presentasi pada `README_VIDEO_LINK.txt`.
- Pembagian tugas nyata setiap anggota (laporan memakai placeholder `[kontribusi]`).

## Batasan sistem

- Model deterministik terhadap facts yang dimasukkan. Prolog tidak memverifikasi kebenaran data lapangan.
- Kategori kualitatif (`lama`, `sempit`, `rendah`) tidak menyimpan nilai numerik.
- FOL dasar tidak memiliki dimensi waktu dan koordinat spasial.
- Kandidat rute alternatif bukan bukti rute tercepat atau teraman. Klaim optimal membutuhkan data graf lengkap (jarak, waktu tempuh, kondisi ruas terkini, kapasitas kendaraan, hidran) dan algoritma optimasi terpisah.
- `\+` (negation as failure) tidak digunakan dalam pembuktian CNF utama karena tidak selalu sama dengan negasi klasik FOL.

## Versi yang diuji

| Komponen | Versi |
|---|---|
| Python | 3.14.6 |
| SWI-Prolog | 10.0.2 for x64-win64 |
| PySwip | 0.3.3 |
| Streamlit | 1.69.0 |
| pytest | 9.2.0 |

## Referensi

- Spesifikasi Tugas Besar EAS Matematika Diskrit Graf: Kompilasi FOL dan PySwip.
- Modul 6: Pengenalan Prolog Interface Python.
- Modul 7: Logika Orde Pertama (FOL) dan Variabel dalam PySwip.
- Modul 9: Unifikasi dan Resolusi (Mekanisme Inferensi Prolog).
- Dokumentasi dan log pengujian aktual: `docs/catatan_pengujian.md`.
