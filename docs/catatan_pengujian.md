# Catatan Pengujian Aktual

Dokumen ini mencatat versi perangkat lunak, perintah yang dijalankan, keluaran aktual, dan keterbatasan pengujian.

## 1. Lingkungan pengujian

Tanggal pengujian: 27 Desember 2026.

| Komponen | Versi / keterangan | Perintah verifikasi |
|---|---|---|
| Sistem operasi | Windows 11 (x64) | - |
| Python | 3.14.6 | `python --version` |
| SWI-Prolog | 10.0.2 for x64-win64 | `swipl --version` |
| PySwip | 0.3.3 | `pip show pyswip` |
| Streamlit | 1.69.0 | `pip show streamlit` |
| pytest | 9.2.0 | `pip show pytest` |
| python-docx | 1.2.0 (pembuatan laporan) | `pip show python-docx` |
| python-pptx | 1.0.2 (pembuatan presentasi) | `pip show python-pptx` |
| Browser | Chromium/Edge melalui browser harness (viewport 1280 x 1700) | - |

Keluaran aktual verifikasi versi:

```text
SWI-Prolog version 10.0.2 for x64-win64
Python 3.14.6
Name: pyswip
Version: 0.3.3
Name: streamlit
Version: 1.69.0
Name: pytest
Version: 9.2.0
```

## 2. Instalasi

Perintah yang dijalankan pada venv bersih (di luar folder submission):

```bash
python -m venv .venv
.venv/Scripts/python.exe -m pip install pyswip==0.3.3 streamlit==1.69.0 python-docx==1.2.0 python-pptx==1.0.2 pillow pytest
```

`requirements.txt` berisi `pyswip==0.3.3`, `streamlit==1.69.0`, dan `pytest==9.2.0`. SWI-Prolog 10.0.2 dipasang sebagai prasyarat sistem (bukan paket pip).

## 3. Pemeriksaan sintaks Knowledge Base

Perintah:

```bash
cd submission
swipl -q -t halt -g "consult('prolog_kb.pl')"
```

Hasil: exit code 0, tanpa pesan error (`SWIPL_CONSULT_OK`).

## 4. Pengujian otomatis

Perintah:

```bash
cd submission
python -m pytest tests/test_kb.py -v
```

Keluaran aktual (ringkas; 18 lulus):

```text
tests/test_kb.py::test_eight_required_queries[Q1-akses_terhambat(E)-expected0] PASSED [  5%]
tests/test_kb.py::test_eight_required_queries[Q2-ruas_ditutup(E)-expected1] PASSED [ 11%]
tests/test_kb.py::test_eight_required_queries[Q3-butuh_rute_alternatif(R)-expected2] PASSED [ 16%]
tests/test_kb.py::test_eight_required_queries[Q4-rute_kandidat_alternatif(A)-expected3] PASSED [ 22%]
tests/test_kb.py::test_eight_required_queries[Q5-akses_tertutup(X, Y)-expected4] PASSED [ 27%]
tests/test_kb.py::test_eight_required_queries[Q6-respons_terhambat(X, Y)-expected5] PASSED [ 33%]
tests/test_kb.py::test_eight_required_queries[Q7-butuh_rute_dinamis(X, Y)-expected6] PASSED [ 38%]
tests/test_kb.py::test_eight_required_queries[Q8-prioritas_pembukaan_koridor(Y)-expected7] PASSED [ 44%]
tests/test_kb.py::test_chain_step_p PASSED                               [ 50%]
tests/test_kb.py::test_chain_step_q PASSED                               [ 55%]
tests/test_kb.py::test_chain_step_r PASSED                               [ 61%]
tests/test_kb.py::test_chain_step_s PASSED                               [ 66%]
tests/test_kb.py::test_negative_ruas_e12_not_closed PASSED               [ 72%]
tests/test_kb.py::test_negative_rute_selatan_no_alternative_needed PASSED [ 77%]
tests/test_kb.py::test_negative_akses_tertutup_jalan_lain PASSED         [ 83%]
tests/test_kb.py::test_kb_has_minimum_facts_and_rules PASSED            [ 88%]
tests/test_kb.py::test_app_consult_kb_literal PASSED                     [ 94%]
tests/test_kb.py::test_app_execute_query_statuses PASSED                 [100%]

============================= 18 passed in 0.52s ==============================
```

Pengujian yang tercakup: 8 query wajib, 4 tahap rantai P/Q/R/S, 3 kasus negatif, jumlah minimal facts/rules, pemanggilan `prolog.consult`, dan klasifikasi status `VALID`/`TIDAK VALID`/`ERROR` pada fungsi aplikasi.

## 5. Output aktual delapan query (PySwip)

Perintah:

```bash
cd submission
python -c "
from pyswip import Prolog
p = Prolog()
p.consult('prolog_kb.pl')
queries = ['akses_terhambat(E)','ruas_ditutup(E)','butuh_rute_alternatif(R)','rute_kandidat_alternatif(A)','akses_tertutup(X, Y)','respons_terhambat(X, Y)','butuh_rute_dinamis(X, Y)','prioritas_pembukaan_koridor(Y)']
for i,q in enumerate(queries,1):
    print(f'Q{i}: ?- {q}. -> {list(p.query(q))}')
"
```

Keluaran aktual:

```text
Q1: ?- akses_terhambat(E). -> [{'E': 'e12'}, {'E': 'e14'}]
Q2: ?- ruas_ditutup(E). -> [{'E': 'e14'}]
Q3: ?- butuh_rute_alternatif(R). -> [{'R': 'rute_utama'}]
Q4: ?- rute_kandidat_alternatif(A). -> [{'A': 'rute_selatan'}]
Q5: ?- akses_tertutup(X, Y). -> [{'X': 'relokasi_pasar_johar', 'Y': 'jalan_barito'}]
Q6: ?- respons_terhambat(X, Y). -> [{'X': 'armada_damkar', 'Y': 'relokasi_pasar_johar'}]
Q7: ?- butuh_rute_dinamis(X, Y). -> [{'X': 'armada_damkar', 'Y': 'e14'}]
Q8: ?- prioritas_pembukaan_koridor(Y). -> [{'Y': 'jalan_barito'}]
```

Perbandingan dengan ekspektasi model:

| No. | Query | Ekspektasi | Hasil aktual | Status |
|---|---|---|---|---|
| 1 | `akses_terhambat(E)` | E=e12, E=e14 | E=e12, E=e14 | Cocok |
| 2 | `ruas_ditutup(E)` | E=e14 | E=e14 | Cocok |
| 3 | `butuh_rute_alternatif(R)` | R=rute_utama | R=rute_utama | Cocok |
| 4 | `rute_kandidat_alternatif(A)` | A=rute_selatan | A=rute_selatan | Cocok |
| 5 | `akses_tertutup(X,Y)` | X=relokasi_pasar_johar, Y=jalan_barito | X=relokasi_pasar_johar, Y=jalan_barito | Cocok |
| 6 | `respons_terhambat(X,Y)` | X=armada_damkar, Y=relokasi_pasar_johar | X=armada_damkar, Y=relokasi_pasar_johar | Cocok |
| 7 | `butuh_rute_dinamis(X,Y)` | X=armada_damkar, Y=e14 | X=armada_damkar, Y=e14 | Cocok |
| 8 | `prioritas_pembukaan_koridor(Y)` | Y=jalan_barito | Y=jalan_barito | Cocok |

Kasus negatif yang diuji:

| Query | Hasil aktual |
|---|---|
| `ruas_ditutup(e12)` | `[]` (e12 padat kerumunan tetapi tidak `tidak_dapat_dilalui`) |
| `butuh_rute_alternatif(rute_selatan)` | `[]` (rute selatan tidak melewati ruas tertutup) |
| `akses_tertutup(relokasi_pasar_johar, e14)` | `[]` (tidak ada fact kerumunan_warga untuk e14) |

## 6. Pengujian aplikasi Streamlit

Perintah:

```bash
cd submission
streamlit run app_inferensi_kebijakan.py
```

Keluaran server aktual (log Streamlit):

```text
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
Network URL: http://192.168.1.2:8501
External URL: http://182.10.129.192:8501
```

Status KB yang tampil di antarmuka:

```text
Status KB: berhasil dimuat dari file eksternal: G:\FOLtubes\submission\prolog_kb.pl
Pemanggilan: prolog.consult('prolog_kb.pl'). Isi: 25 facts, 8 rules (R1-R8), 15 predikat beraritas > 1.
```

Bukti tangkapan layar (file asli di folder `evidence/`):

| File | Isi yang ditampilkan |
|---|---|
| `evidence/kb_status.png` | Judul aplikasi, status KB berhasil dimuat, 8 panel query |
| `evidence/rules_summary.png` | Tab Basis Pengetahuan: ringkasan R1-R8 dalam Prolog dan FOL |
| `evidence/query_01.png` | Q1 `akses_terhambat(E)`: VALID, E = e12, E = e14 |
| `evidence/query_02.png` | Q2 `ruas_ditutup(E)`: VALID, E = e14 |
| `evidence/query_03.png` | Q3 `butuh_rute_alternatif(R)`: VALID, R = rute_utama |
| `evidence/query_04.png` | Q4 `rute_kandidat_alternatif(A)`: VALID, A = rute_selatan |
| `evidence/query_05.png` | Q5 `akses_tertutup(X, Y)`: VALID, X = relokasi_pasar_johar, Y = jalan_barito |
| `evidence/query_06.png` | Q6 `respons_terhambat(X, Y)`: VALID, X = armada_damkar, Y = relokasi_pasar_johar |
| `evidence/query_07.png` | Q7 `butuh_rute_dinamis(X, Y)`: VALID, X = armada_damkar, Y = e14 |
| `evidence/query_08.png` | Q8 `prioritas_pembukaan_koridor(Y)`: VALID, Y = jalan_barito |
| `evidence/custom_valid.png` | Query kustom `ruas_ditutup(e14).`: VALID, tanpa binding variabel (proposisi) |
| `evidence/custom_tidak_valid.png` | Query kustom `ruas_ditutup(e12)`: TIDAK VALID |
| `evidence/custom_error.png` | Query kustom `akses_terhambat(E`: ERROR dengan pesan PrologError |

### 6.1 Query kustom aktual

1. Query valid (proposisi, tanpa binding): input `ruas_ditutup(e14).`

   ```text
   Query: ruas_ditutup(e14)
   Status: VALID. Query terbukti dan menghasilkan minimal satu solusi.
   Binding variabel:
   (tanpa binding variabel - proposisi terbukti benar)
   ```

2. Query tanpa solusi: input `ruas_ditutup(e12)`

   ```text
   Query: ruas_ditutup(e12)
   Status: TIDAK VALID. Query valid secara sintaks, tetapi tidak ada solusi yang dapat dibuktikan dari KB.
   ```

3. Query bersintaks salah: input `akses_terhambat(E`

   ```text
   Query: akses_terhambat(E
   Status: ERROR. Query gagal dieksekusi.
   PrologError: Caused by: 'akses_terhambat(E'. Returned: 'error(syntax_error(operator_expected), string(b'akses_terhambat(E . ', 17))'.
   ```

Setelah query ERROR, sesi Prolog tetap dapat menjalankan query berikutnya (diuji: `tidak_ada_predikat(X)` diikuti `akses_tertutup(X, Y)` tetap mengembalikan `X = relokasi_pasar_johar, Y = jalan_barito`).

## 7. Pengujian dari direktori kerja lain

Perintah:

```bash
cd C:\Users\aaiqb
python -m pytest G:/FOLtubes/submission/tests/test_kb.py -q
```

Hasil aktual: `18 passed in 0.55s`.

Perintah:

```bash
cd C:\Users\aaiqb
streamlit run G:/FOLtubes/submission/app_inferensi_kebijakan.py --server.port 8502 --server.headless true
```

Hasil aktual di browser: halaman tampil dengan `Status KB: berhasil dimuat dari file eksternal: G:\FOLtubes\submission\prolog_kb.pl`. Pemanggilan `prolog.consult('prolog_kb.pl')` tetap menemukan file karena aplikasi menetapkan `working_directory` SWI-Prolog ke folder file aplikasi sebelum consult.

## 8. Keterbatasan dan catatan masalah yang ditemukan

1. Direktori kerja SWI-Prolog pada Windows tidak mengikuti direktori kerja Python. Pengujian pertama dari `C:\Users\aaiqb` gagal dengan pesan `source_sink 'c:/users/aaiqb/prolog_kb.pl' does not exist` walaupun Python sudah menjalankan `os.chdir()`. Perbaikan: aplikasi menjalankan `working_directory(_, '<folder aplikasi>')` pada sesi Prolog sebelum `prolog.consult('prolog_kb.pl')`. Setelah perbaikan, pengujian ulang berhasil.
2. SWI-Prolog bukan paket pip sehingga harus dipasang terpisah; `requirements.txt` mencatatnya sebagai prasyarat sistem.
3. `pyswip` menambahkan tanda titik di akhir query secara internal; aplikasi tetap menormalkan query dengan `strip().rstrip('.')` agar query kustom dengan atau tanpa titik dapat dijalankan.
4. Predikat yang tidak didefinisikan di KB menghasilkan `PrologError` (status `ERROR`), berbeda dari query valid tanpa solusi (status `TIDAK VALID`).
5. Nama anggota kelompok, NIM, dosen pengampu, dan tautan video belum tersedia dari sumber yang diberikan sehingga laporan memakai placeholder dan `README_VIDEO_LINK.txt` belum berisi URL final.
6. Pengujian dilakukan pada satu mesin (Windows 11); pengujian pada komputer lain mengikuti README belum dilakukan secara fisik.
