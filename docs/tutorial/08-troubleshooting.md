# 8. Troubleshooting

- `swipl` tidak dikenali:
  SWI-Prolog belum masuk PATH. Buka ulang terminal setelah instalasi, atau tambahkan
  folder bin SWI-Prolog (biasanya C:\Program Files\swipl\bin) ke PATH.
- `ModuleNotFoundError: No module named 'pyswip'` atau `'streamlit'`:
  venv belum aktif atau `pip install -r requirements.txt` belum dijalankan.
- `ModuleNotFoundError: No module named 'pytest'`:
  pytest termasuk requirements.txt; jalankan install ulang di venv yang sama.
- `streamlit: command not found`:
  gunakan `.venv\Scripts\python -m streamlit run app_inferensi_kebijakan.py`.
- Port 8501 sudah dipakai:
  tambahkan `--server.port 8502`.
- PowerShell menolak Activate.ps1:
  jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, atau pakai Command Prompt.
- Status KB gagal dimuat:
  pastikan prolog_kb.pl ada di folder yang sama dengan app_inferensi_kebijakan.py
  dan perintah dijalankan dari folder proyek.

Navigasi: [Daftar Isi](00-daftar-isi.md) | [Sebelumnya: Pengujian](07-pengujian.md) | [Berikutnya: Struktur dan Batasan](09-struktur-dan-batasan.md)
