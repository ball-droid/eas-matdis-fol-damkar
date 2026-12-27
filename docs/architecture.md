# Arsitektur Aplikasi

## Komponen

```text
prolog_kb.pl                     Knowledge Base (25 facts, 8 rules, komentar FOL)
        |
        | prolog.consult('prolog_kb.pl')
        v
app_inferensi_kebijakan.py      Antarmuka Streamlit
        |-- load_knowledge_base()      memuat SWI-Prolog + KB (sekali per sesi)
        |-- init_session_state()       menyimpan objek Prolog dan hasil di st.session_state
        |-- execute_query()            menjalankan query dan mengklasifikasikan status
        |-- render_kb_status()         status KB
        |-- render_rule_summary()      ringkasan R1-R8
        |-- render_query_test_module() 8 tombol/expander query wajib
        |-- render_custom_query_module() input query kustom
        v
tests/test_kb.py                pytest: 18 pengujian
```

## Alur pemuatan KB

1. `init_session_state()` memeriksa apakah `STATE_KB_LOADED` sudah ada di `st.session_state`.
2. Jika belum ada, `load_knowledge_base()` membuat satu objek `Prolog()`, menetapkan `working_directory/2` SWI-Prolog ke folder aplikasi, lalu memanggil `prolog.consult('prolog_kb.pl')`.
3. Objek Prolog disimpan di `st.session_state["prolog"]`. Interaksi berikutnya (klik tombol, input kustom) memakai objek yang sama sehingga KB tidak dimuat ulang.
4. Jika KB gagal dimuat, aplikasi menampilkan status gagal dan menghentikan pengujian dengan `st.stop()`.

## Klasifikasi hasil query

| Status | Kondisi |
|---|---|
| `VALID` | `list(prolog.query(...))` tidak kosong; setiap solusi ditampilkan sebagai `Var = nilai` |
| `TIDAK VALID` | query benar secara sintaks tetapi `list(prolog.query(...))` kosong |
| `ERROR` | `prolog.query(...)` melempar exception (sintaks salah, predikat tidak dikenal, dsb.) atau query kosong |

Query proposisional (tanpa variabel) mengembalikan `[{}]` dan ditampilkan sebagai `(tanpa binding variabel - proposisi terbukti benar)`. Status ditampilkan sebagai teks biasa (`Status: VALID`, `Status: TIDAK VALID`, `Status: ERROR`) tanpa kotak berwarna.

## Penyimpanan hasil

Hasil delapan query disimpan di `st.session_state["query_results"]` dengan kunci `Q1` sampai `Q8`. Hasil query kustom disimpan di `st.session_state["custom_result"]`. Hasil tetap tampil setelah rerun Streamlit sampai tombol yang sama ditekan lagi.

## Penanganan error

- Kegagalan memuat SWI-Prolog atau file KB ditangkap di `load_knowledge_base()` dan ditampilkan sebagai pesan error.
- Kegagalan eksekusi query ditangkap di `execute_query()` dan dikembalikan sebagai status `ERROR` beserta teks exception asli.
- Setelah query `ERROR`, sesi Prolog tetap dapat menjalankan query berikutnya (sudah diuji).
