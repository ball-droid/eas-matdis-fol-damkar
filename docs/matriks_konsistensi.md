# Matriks Konsistensi Dokumen dan Artefak

Matriks ini memeriksa kesesuaian nama predikat, konstanta, query, binding, dan hasil antara:
- `prolog_kb.pl` (KB)
- `app_inferensi_kebijakan.py` (aplikasi)
- `tests/test_kb.py` (pengujian)
- `README.md`, `docs/catatan_pengujian.md`
- `Laporan_Akhir.docx` / `Laporan_Akhir.pdf`
- `Presentasi_EAS.pptx` / `Presentasi_EAS.pdf`

## 1. Struktur Knowledge Base

| Butir | Nilai konsisten | KB | Aplikasi | Tes | README | Catatan | Laporan | PPT |
|---|---|---|---|---|---|---|---|---|
| File KB | `prolog_kb.pl` | Ya | Ya | Ya | Ya | Ya | Ya | Ya |
| Pemanggilan | `prolog.consult('prolog_kb.pl')` | - | Ya | Ya | Ya | Ya | Ya | Ya |
| Jumlah facts | 25 (15 ETS + 10 Modul 7) | Ya | Ya | Ya (>=15) | Ya | Ya | Ya | Ya |
| Jumlah rules | 8 (R1-R8) | Ya | Ya | Ya (>=8) | Ya | Ya | Ya | Ya |
| Predikat aritas > 1 | 15 | Ya | Ya | - | Ya | Ya | Ya | Ya |
| Rantai P-Q-R-S | `akses_terhambat(e14)` -> `ruas_ditutup(e14)` -> `butuh_rute_alternatif(rute_utama)` -> `rute_kandidat_alternatif(rute_selatan)` | Ya | Ya | Ya | Ya | Ya | Ya | Ya |

## 2. Delapan query wajib

| No. | Query | Binding aktual | Aplikasi | Tes | README/Catatan | Laporan | PPT |
|---|---|---|---|---|---|---|---|
| 1 | `akses_terhambat(E)` | E=e12; E=e14 | VALID | PASS | Ya | Ya | Ya |
| 2 | `ruas_ditutup(E)` | E=e14 | VALID | PASS | Ya | Ya | Ya |
| 3 | `butuh_rute_alternatif(R)` | R=rute_utama | VALID | PASS | Ya | Ya | Ya |
| 4 | `rute_kandidat_alternatif(A)` | A=rute_selatan | VALID | PASS | Ya | Ya | Ya |
| 5 | `akses_tertutup(X,Y)` | X=relokasi_pasar_johar; Y=jalan_barito | VALID | PASS | Ya | Ya | Ya |
| 6 | `respons_terhambat(X,Y)` | X=armada_damkar; Y=relokasi_pasar_johar | VALID | PASS | Ya | Ya | Ya |
| 7 | `butuh_rute_dinamis(X,Y)` | X=armada_damkar; Y=e14 | VALID | PASS | Ya | Ya | Ya |
| 8 | `prioritas_pembukaan_koridor(Y)` | Y=jalan_barito | VALID | PASS | Ya | Ya | Ya |

## 3. Analisis teoritis

| Butir | Nilai konsisten | KB | Laporan | PPT |
|---|---|---|---|---|
| Rule MGU | R6 `respons_terhambat(X,Y)` | R6 | Bab V | Slide MGU |
| Goal MGU | `respons_terhambat(armada_damkar, relokasi_pasar_johar)` | - | Bab V | Slide MGU |
| MGU tahap 1 | `{X/armada_damkar, Y/relokasi_pasar_johar}` | - | Bab V | Slide MGU |
| CNF R6 | `not ruang_manuver(X,Y,kondisi(terbatas)) or not penguraian_massa(Y,lama) or respons_terhambat(X,Y)` | R6 | Bab V | Slide Resolusi |
| Resolusi | 3 langkah sampai klausa kosong | - | Bab V | Slide Resolusi |

## 4. Status hasil kustom

| Query kustom | Status | Bukti |
|---|---|---|
| `ruas_ditutup(e14).` | VALID, tanpa binding variabel | `evidence/custom_valid.png` |
| `ruas_ditutup(e12)` | TIDAK VALID | `evidence/custom_tidak_valid.png` |
| `akses_terhambat(E` | ERROR | `evidence/custom_error.png` |

## 5. Versi lingkungan

| Komponen | Versi | README | Catatan | Laporan |
|---|---|---|---|---|
| Python | 3.14.6 | Ya | Ya | Ya |
| SWI-Prolog | 10.0.2 for x64-win64 | Ya | Ya | Ya |
| PySwip | 0.3.3 | Ya | Ya | Ya |
| Streamlit | 1.69.0 | Ya | Ya | Ya |
| pytest | 9.2.0 | Ya | Ya | Ya |

## 6. Klaim yang sengaja TIDAK dibuat

- Rute selatan bukan terbukti rute tercepat atau teraman; KB hanya menyimpulkan `rute_kandidat_alternatif(rute_selatan)`.
- Jarak 532 meter hanya untuk `e14` (Jl. Barito) sesuai Modul 7, tidak digeneralisasi ke ruas lain.
- Tidak ada klaim pengujian lintas komputer fisik selain verifikasi dari direktori kerja berbeda.
- Tidak ada identitas anggota atau dosen yang dikarang; placeholder `[Nama Anggota 1]`, `[NIM]`, dsb. dipakai.
