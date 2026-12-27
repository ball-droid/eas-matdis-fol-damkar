# Setup Lingkungan

## Prasyarat sistem

1. SWI-Prolog 10.0.x (diuji 10.0.2 for x64-win64). Unduh dari https://www.swi-prolog.org/download/.
   Pastikan perintah berikut berhasil di terminal:
   ```bash
   swipl --version
   ```
2. Python 3.14.6 (diuji). Versi lebih lama mungkin berfungsi selama `pyswip` dan `streamlit` terpasang, tetapi belum diuji.

## Memasang library Python

Dari folder `submission/`:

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

Isi `requirements.txt`:
- `pyswip==0.3.3`
- `streamlit==1.69.0`
- `pytest==9.2.0`

## Menjalankan aplikasi

```bash
streamlit run app_inferensi_kebijakan.py
```

Aplikasi membuka http://localhost:8501. Jika dijalankan dari direktori kerja lain, gunakan path lengkap ke `app_inferensi_kebijakan.py`; aplikasi menetapkan direktori kerja SWI-Prolog ke folder file aplikasi sehingga `prolog.consult('prolog_kb.pl')` tetap menemukan KB.

## Menjalankan pengujian

```bash
python -m pytest tests/test_kb.py -v
```

Hasil yang diharapkan: 18 passed.

## Catatan

- Folder `.venv` dan `__pycache__` tidak boleh dikumpulkan.
- `Laporan_Akhir.docx/.pdf` dan `Presentasi_EAS.pptx/.pdf` adalah deliverable akademik dan diabaikan oleh `.gitignore`.
- Format laporan mengikuti standar akademik formal karena template resmi Polban tidak disertakan.
