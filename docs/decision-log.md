# Decision Log

| No | Keputusan | Alasan |
|---|---|---|
| 1 | Menulis ulang KB dari nol sesuai rancangan brief, tidak menyalin aturan ETS lama (`rute_aman`, `rute_disarankan`) | Brief menetapkan 8 rules minimum (R1-R8) dengan rantai P-Q-R-S. Rule lama `rute_aman(R) :- rute(R), \+ butuh_rute_alternatif(R)` berisiko menjadi fallacy "aman karena tidak butuh alternatif" dan menggunakan `\+` yang tidak sama dengan negasi klasik FOL |
| 2 | Mempertahankan 15 facts ETS dan 10 facts Modul 7 persis | Brief mewajibkan data proyek dipertahankan tanpa mengarang jarak/keadaan jalan lain |
| 3 | R4 menghasilkan `rute_kandidat_alternatif`, bukan `rute_disarankan` atau `rute_aman` | Menegaskan bahwa hasil hanya kandidat; KB tidak membuktikan rute tercepat/teraman |
| 4 | Memuat KB sekali di `st.session_state` | Spesifikasi EAS: KB tidak boleh diinisialisasi ulang pada setiap interaksi |
| 5 | Menetapkan `working_directory/2` SWI-Prolog sebelum consult | Pengujian aktual dari C:\Users\aaiqb gagal dengan `source_sink ... does not exist` walau Python sudah `os.chdir()`. Perbaikan ini membuat path relatif `prolog_kb.pl` tetap benar dari direktori mana pun |
| 6 | Membedakan `VALID`, `TIDAK VALID`, `ERROR` | Brief EAS menuntut status hasil yang tidak menyesatkan; predikat tidak dikenal/error sintaks tidak boleh disamakan dengan query yang tidak valid |
| 7 | Memakai stateless render untuk hasil query (disimpan di session_state) | Agar hasil tidak hilang setelah rerun dan pengguna dapat membandingkan 8 query |
| 8 | Tidak memakai library graf atau algoritma shortest path | Fokus tugas adalah FOL/Prolog/PySwip; brief melarang klaim optimasi rute tanpa data dan algoritma pendukung |
| 9 | Laporan memakai placeholder identitas `[Nama Anggota ...]` | Data identitas tidak tersedia dari sumber; brief melarang mengarang nama/NIM/dosen |
| 10 | Menyederhanakan `app_inferensi_kebijakan.py` dan `tests/test_kb.py` (tanpa type hint, data tampilan berbentuk tuple, kunci `st.session_state` ditulis langsung) | Agar kode mudah dibaca seperti kode praktikum biasa. Perilaku, nama fungsi, teks antarmuka, dan hasil 18 pengujian tidak berubah |
