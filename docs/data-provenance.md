# Provenance Data

Seluruh data pada Knowledge Base diambil dari dokumen tugas yang diberikan. Tidak ada data lapangan baru yang dikarang.

| Sumber | Butir yang dipakai |
|---|---|
| Arsip ETS `prolog_kb.pl` | 15 facts topologi: `ruas_jalan/1` (e12, e13, e14), `rute/1` (rute_utama, rute_selatan), `melewati/2` (rute utama: e12, e13, e14; rute selatan: jl_haryono, jl_bugangan, jl_tirtoyoso), `alternatif_dari(rute_selatan, rute_utama)`, `dipadati_kerumunan/1` (e12, e14), `tidak_dapat_dilalui/1` (e14) |
| Modul 7 Tugas A.1 | 5 facts relasional: `kerumunan_warga/2`, `kepatuhan_warga/2`, `akses_jalan/2`, `parkir_liar/2`, `penguraian_massa/2` |
| Modul 7 Tugas A.2 | 5 facts berstruktur: `koordinasi/2`, `distribusi_armada/2`, `navigasi/2`, `rerouting/4`, `ruang_manuver/3` |
| Modul 7 | Keterangan bahwa `e14` adalah ruas Jl. Barito dengan jarak 532 meter sesuai data graf kelompok (`tubes matdis.pdf`, bagian Pemodelan Graf dan Topologi Vertex & Titik Hambatan) |
| Modul 6 | Isu kontemporer, narasi Fishbone enam faktor, 10 akar masalah proposisional |
| Brief EAS | Delapan rules R1-R8, rantai P-Q-R-S, delapan query wajib, ketentuan analisis MGU/CNF/resolusi |

## Catatan

- Jarak `532` meter hanya muncul pada `jarak_meter(532)` di fact `rerouting/4` untuk ruas `e14`.
- Kategori `lama`, `sempit`, `rendah`, `menumpuk`, `terbatas`, `statis`, `tidak_otomatis`, `terpisah` adalah kategori kualitatif dari dokumen sumber.
- Nama anggota kelompok, NIM, dosen pengampu, dan URL video tidak dapat diverifikasi dari sumber yang tersedia sehingga ditulis sebagai placeholder.
