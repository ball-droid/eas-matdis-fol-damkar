# 4. Menjalankan Aplikasi

Dari folder proyek D:\eas-matdis-fol-damkar, dengan venv aktif:

    streamlit run app_inferensi_kebijakan.py

Atau tanpa mengaktifkan venv:

    .venv\Scripts\python -m streamlit run app_inferensi_kebijakan.py

Streamlit menampilkan URL berikut di terminal:

    Local URL: http://localhost:8501

Buka URL tersebut di browser. Tekan Ctrl+C di terminal untuk menghentikan server.

Jika port 8501 sedang dipakai:

    streamlit run app_inferensi_kebijakan.py --server.port 8502

Mode tanpa membuka browser otomatis:

    streamlit run app_inferensi_kebijakan.py --server.headless true

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Instalasi](03-instalasi.md) | [Berikutnya: Menggunakan UI](05-menggunakan-ui.md)
