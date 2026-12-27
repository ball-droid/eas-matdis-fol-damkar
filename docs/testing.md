# Panduan Pengujian

## Pengujian otomatis

```bash
cd submission
python -m pytest tests/test_kb.py -v
```

Cakupan `tests/test_kb.py`:
- delapan query wajib beserta binding yang diharapkan;
- empat langkah rantai P, Q, R, S secara terpisah;
- tiga kasus negatif;
- jumlah minimal facts (15) dan rules (8) serta variabel pada setiap rule;
- pemanggilan `prolog.consult('prolog_kb.pl')` pada aplikasi;
- klasifikasi status `VALID`, `TIDAK VALID`, `ERROR` pada `execute_query()`.

## Pengujian manual Streamlit

1. Jalankan `streamlit run app_inferensi_kebijakan.py`.
2. Pastikan status KB: `Status KB: berhasil dimuat dari file eksternal: ...`.
3. Buka panel Q1 sampai Q8 dan tekan tombol `UJI Q1` sampai `UJI Q8`.
4. Bandingkan hasil dengan tabel di `docs/catatan_pengujian.md`.
5. Uji query kustom:
   - `ruas_ditutup(e14).` -> `VALID` tanpa binding variabel.
   - `ruas_ditutup(e12)` -> `TIDAK VALID`.
   - `akses_terhambat(E` -> `ERROR`.
6. Buka tab `Basis Pengetahuan` untuk melihat ringkasan R1-R8 dan isi `prolog_kb.pl`.

## Pengujian dari direktori kerja lain

```bash
cd C:\Users\aaiqb
python -m pytest G:/FOLtubes/submission/tests/test_kb.py -q
streamlit run G:/FOLtubes/submission/app_inferensi_kebijakan.py --server.port 8502 --server.headless true
```

Hasil aktual: pytest `18 passed`; aplikasi menampilkan status KB berhasil dimuat.

## Bukti

Screenshot hasil aktual tersimpan di `evidence/` dengan nama `query_01.png` sampai `query_08.png`, `kb_status.png`, `rules_summary.png`, `custom_valid.png`, `custom_tidak_valid.png`, dan `custom_error.png`.
