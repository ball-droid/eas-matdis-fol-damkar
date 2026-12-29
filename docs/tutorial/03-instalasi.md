# 3. Instalasi

## 3.1 Clone ke Folder Tertentu

Buka terminal di folder induk yang diinginkan (contoh D:\), lalu jalankan:

    cd /d D:\
    git clone https://github.com/ball-droid/eas-matdis-fol-damkar
    cd eas-matdis-fol-damkar

Hasilnya folder D:\eas-matdis-fol-damkar yang berisi langsung file proyek
(app_inferensi_kebijakan.py, prolog_kb.pl, tests, docs, evidence).

## 3.2 Buat Virtual Environment

Windows Command Prompt:

    python -m venv .venv
    .venv\Scripts\activate

Windows PowerShell (jika muncul error script tidak diizinkan, jalankan sekali:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`):

    .\.venv\Scripts\Activate.ps1

Git Bash / Linux / macOS:

    python -m venv .venv
    source .venv/bin/activate

Prompt terminal akan menampilkan prefix (.venv).

## 3.3 Install Dependensi

Pastikan venv aktif, lalu jalankan dari folder proyek:

    pip install -r requirements.txt

Isi requirements.txt:
- pyswip==0.3.3
- streamlit==1.69.0
- pytest==9.2.0

Cek cepat:

    python -c "import pyswip, streamlit, pytest; print('deps ok')"

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Prasyarat](02-prasyarat.md) | [Berikutnya: Menjalankan Aplikasi](04-menjalankan-aplikasi.md)
