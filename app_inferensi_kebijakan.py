# =====================================================================
# APLIKASI INFERENSI KEBIJAKAN BERBASIS FIRST-ORDER LOGIC (FOL)
# Tugas Besar EAS Matematika Diskrit
#
# Topik:
#   Hambatan Akses dan Optimasi Rute Dinamis Armada Pemadam Kebakaran
#   pada Kasus Kebakaran Area Relokasi Pasar Johar.
#
# Cara menjalankan:
#   1. Pastikan SWI-Prolog terpasang dan dapat dipanggil dari Python.
#   2. Pasang dependencies: pip install -r requirements.txt
#   3. Dari folder ini jalankan:
#        streamlit run app_inferensi_kebijakan.py
#
# Struktur file:
#   - prolog_kb.pl                  : Knowledge Base (facts + rules)
#   - app_inferensi_kebijakan.py   : antarmuka pengujian (file ini)
#   - tests/test_kb.py             : pengujian delapan query wajib
#
# Catatan desain:
#   - Facts dan rules TIDAK ditulis di file Python ini. Seluruh isi KB
#     berada di file eksternal prolog_kb.pl dan dimuat dengan
#     prolog.consult('prolog_kb.pl').
#   - Objek Prolog disimpan di st.session_state agar KB tidak dimuat
#     ulang pada setiap interaksi Streamlit.
#   - Status hasil dibedakan: VALID (ada solusi), TIDAK VALID (query
#     benar tetapi tidak ada solusi), ERROR (query gagal/sintaks salah).
#   - KB mengidentifikasi kandidat rute alternatif; KB tidak membuktikan
#     rute tercepat atau teraman.
# =====================================================================

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import streamlit as st
from pyswip import Prolog

# ---------------------------------------------------------------------
# KONSTANTA
# ---------------------------------------------------------------------

# Nama file KB eksternal (berada satu folder dengan file aplikasi ini).
KB_FILENAME = "prolog_kb.pl"
BASE_DIR = Path(__file__).resolve().parent
KB_PATH = BASE_DIR / KB_FILENAME

# Judul aplikasi sesuai spesifikasi EAS.
APP_TITLE = (
    "Analisis Inferensi Kebijakan Isu Hambatan Akses dan Optimasi Rute "
    "Dinamis Armada Pemadam Kebakaran pada Kasus Kebakaran Area "
    "Relokasi Pasar Johar"
)

# Kunci-kunci st.session_state agar penamaan konsisten.
STATE_PROLOG = "prolog"
STATE_KB_LOADED = "kb_loaded"
STATE_KB_ERROR = "kb_error"
STATE_QUERY_RESULTS = "query_results"
STATE_CUSTOM_RESULT = "custom_result"

# Ringkasan delapan rules yang ditampilkan di halaman utama.
# Daftar ini hanya deskripsi untuk tampilan; aturan sebenarnya ada di
# prolog_kb.pl.
RULE_SUMMARY = [
    {
        "kode": "R1",
        "nama": "akses_terhambat/1",
        "deskripsi": (
            "Ruas jalan yang dipadati kerumunan dinyatakan aksesnya "
            "terhambat."
        ),
        "fol": "forall E ((ruas_jalan(E) ^ dipadati_kerumunan(E)) -> akses_terhambat(E))",
    },
    {
        "kode": "R2",
        "nama": "ruas_ditutup/1",
        "deskripsi": (
            "Ruas yang aksesnya terhambat dan tidak dapat dilalui "
            "dinyatakan ditutup."
        ),
        "fol": "forall E ((akses_terhambat(E) ^ tidak_dapat_dilalui(E)) -> ruas_ditutup(E))",
    },
    {
        "kode": "R3",
        "nama": "butuh_rute_alternatif/1",
        "deskripsi": (
            "Rute yang melewati ruas tertutup membutuhkan rute alternatif."
        ),
        "fol": (
            "forall R forall E ((rute(R) ^ melewati(R, E) ^ ruas_ditutup(E)) "
            "-> butuh_rute_alternatif(R))"
        ),
    },
    {
        "kode": "R4",
        "nama": "rute_kandidat_alternatif/1",
        "deskripsi": (
            "Rute yang berelasi alternatif_dari rute yang membutuhkan "
            "alternatif menjadi kandidat rute alternatif."
        ),
        "fol": (
            "forall A forall R ((butuh_rute_alternatif(R) ^ alternatif_dari(A, R)) "
            "-> rute_kandidat_alternatif(A))"
        ),
    },
    {
        "kode": "R5",
        "nama": "akses_tertutup/2",
        "deskripsi": (
            "Akses area pasar tertutup bila ada kerumunan warga, parkir "
            "liar menumpuk, dan akses jalan sempit."
        ),
        "fol": (
            "forall X forall Y ((kerumunan_warga(X, Y) ^ parkir_liar(X, menumpuk) "
            "^ akses_jalan(X, sempit)) -> akses_tertutup(X, Y))"
        ),
    },
    {
        "kode": "R6",
        "nama": "respons_terhambat/2",
        "deskripsi": (
            "Ruang manuver terbatas dan penguraian massa lama menghambat "
            "respons armada."
        ),
        "fol": (
            "forall X forall Y ((ruang_manuver(X, Y, kondisi(terbatas)) "
            "^ penguraian_massa(Y, lama)) -> respons_terhambat(X, Y))"
        ),
    },
    {
        "kode": "R7",
        "nama": "butuh_rute_dinamis/2",
        "deskripsi": (
            "Navigasi statis dan rerouting tidak otomatis menimbulkan "
            "kebutuhan rute dinamis."
        ),
        "fol": (
            "forall X forall Y forall D ((navigasi(X, jenis(statis)) ^ "
            "rerouting(X, Y, status(tidak_otomatis), jarak_meter(D))) "
            "-> butuh_rute_dinamis(X, Y))"
        ),
    },
    {
        "kode": "R8",
        "nama": "prioritas_pembukaan_koridor/1",
        "deskripsi": (
            "Akses tertutup pada area pasar dan ruang manuver terbatas "
            "menjadi dasar prioritas pembukaan koridor."
        ),
        "fol": (
            "forall Y ((akses_tertutup(relokasi_pasar_johar, Y) ^ "
            "ruang_manuver(armada_damkar, relokasi_pasar_johar, kondisi(terbatas))) "
            "-> prioritas_pembukaan_koridor(Y))"
        ),
    },
]

# Delapan query wajib yang diuji melalui tombol terpisah.
# Setiap entri berisi kode, judul, query Prolog, dan penjelasan tujuan.
QUERY_ITEMS = [
    {
        "kode": "Q1",
        "judul": "Q1 - Akses ruas terhambat",
        "query": "akses_terhambat(E)",
        "tujuan": (
            "Menguji R1: ruas jalan mana yang aksesnya terhambat karena "
            "dipadati kerumunan?"
        ),
    },
    {
        "kode": "Q2",
        "judul": "Q2 - Ruas jalan ditutup",
        "query": "ruas_ditutup(E)",
        "tujuan": (
            "Menguji R2: ruas mana yang aksesnya terhambat dan tidak dapat "
            "dilalui sehingga dinyatakan ditutup?"
        ),
    },
    {
        "kode": "Q3",
        "judul": "Q3 - Rute butuh alternatif",
        "query": "butuh_rute_alternatif(R)",
        "tujuan": (
            "Menguji R3: rute mana yang melewati ruas tertutup sehingga "
            "membutuhkan rute alternatif?"
        ),
    },
    {
        "kode": "Q4",
        "judul": "Q4 - Kandidat rute alternatif",
        "query": "rute_kandidat_alternatif(A)",
        "tujuan": (
            "Menguji R4: rute mana yang menjadi kandidat alternatif "
            "(bukan bukti rute tercepat/teraman)?"
        ),
    },
    {
        "kode": "Q5",
        "judul": "Q5 - Akses area tertutup",
        "query": "akses_tertutup(X, Y)",
        "tujuan": (
            "Menguji R5: lokasi dan jalan mana yang aksesnya tertutup karena "
            "kerumunan, parkir liar menumpuk, dan akses sempit?"
        ),
    },
    {
        "kode": "Q6",
        "judul": "Q6 - Respons armada terhambat",
        "query": "respons_terhambat(X, Y)",
        "tujuan": (
            "Menguji R6: armada dan lokasi mana yang responsnya terhambat "
            "karena ruang manuver terbatas dan penguraian massa lama?"
        ),
    },
    {
        "kode": "Q7",
        "judul": "Q7 - Kebutuhan rute dinamis",
        "query": "butuh_rute_dinamis(X, Y)",
        "tujuan": (
            "Menguji R7: armada dan ruas mana yang membutuhkan rute dinamis "
            "karena navigasi statis dan rerouting tidak otomatis?"
        ),
    },
    {
        "kode": "Q8",
        "judul": "Q8 - Prioritas pembukaan koridor",
        "query": "prioritas_pembukaan_koridor(Y)",
        "tujuan": (
            "Menguji R8: jalan mana yang menjadi prioritas pembukaan koridor?"
        ),
    },
]


# ---------------------------------------------------------------------
# FUNGSI PEMUATAN KNOWLEDGE BASE
# ---------------------------------------------------------------------

def load_knowledge_base() -> tuple[Prolog | None, str | None]:
    """Muat SWI-Prolog dan consult prolog_kb.pl.

    Mengembalikan (prolog, error). Jika berhasil, error bernilai None.
    File KB dicari relatif terhadap folder file aplikasi ini agar tidak
    rusak ketika aplikasi dijalankan dari direktori berbeda.
    """
    try:
        # Pastikan proses Python berada di folder yang memuat prolog_kb.pl
        # sehingga consult('prolog_kb.pl') selalu menemukan file yang sama.
        os.chdir(BASE_DIR)
        if not KB_PATH.exists():
            return None, f"File Knowledge Base tidak ditemukan: {KB_PATH}"
        prolog = Prolog()
        # Arahkan direktori kerja SWI-Prolog ke folder file aplikasi agar
        # pemanggilan relatif prolog.consult('prolog_kb.pl') tetap benar
        # walaupun aplikasi dijalankan dari direktori kerja lain.
        working_dir = BASE_DIR.as_posix()
        list(prolog.query(f"working_directory(_, '{working_dir}')"))
        prolog.consult(KB_FILENAME)
        return prolog, None
    except Exception as exc:  # noqa: BLE001 - error ditampilkan ke pengguna
        return None, f"{type(exc).__name__}: {exc}"


def init_session_state() -> None:
    """Inisialisasi st.session_state satu kali per sesi.

    Objek Prolog hanya dibuat saat belum ada di session_state sehingga
    KB tidak dimuat ulang setiap pengguna menekan tombol.
    """
    if STATE_KB_LOADED not in st.session_state:
        prolog, error = load_knowledge_base()
        st.session_state[STATE_PROLOG] = prolog
        st.session_state[STATE_KB_LOADED] = prolog is not None
        st.session_state[STATE_KB_ERROR] = error
    if STATE_QUERY_RESULTS not in st.session_state:
        st.session_state[STATE_QUERY_RESULTS] = {}
    if STATE_CUSTOM_RESULT not in st.session_state:
        st.session_state[STATE_CUSTOM_RESULT] = None


# ---------------------------------------------------------------------
# FUNGSI EKSEKUSI QUERY
# ---------------------------------------------------------------------

def format_value(value: Any) -> str:
    """Ubah nilai binding PySwip menjadi string yang dapat dibaca."""
    if isinstance(value, list):
        return "[" + ", ".join(format_value(item) for item in value) + "]"
    return str(value)


def format_solution(solution: dict[str, Any]) -> str:
    """Format satu baris solusi, misalnya 'X = armada_damkar, Y = ...'."""
    if not solution:
        # Query proposisional (tanpa variabel) mengembalikan dict kosong.
        return "(tanpa binding variabel - proposisi terbukti benar)"
    parts = [f"{name} = {format_value(value)}" for name, value in solution.items()]
    return ", ".join(parts)


def execute_query(prolog: Prolog, query_text: str) -> dict[str, Any]:
    """Jalankan satu query Prolog dan klasifikasikan hasilnya.

    Status yang dikembalikan:
      - VALID      : query berhasil dieksekusi dan menghasilkan >= 1 solusi
      - TIDAK VALID: query valid secara sintaks tetapi tidak ada solusi
      - ERROR      : query gagal dieksekusi (sintaks salah, predikat tidak
                      dikenal, atau error Prolog lain)
    """
    query_text = query_text.strip().rstrip(".")
    if not query_text:
        return {
            "status": "ERROR",
            "query": query_text,
            "solutions": [],
            "formatted": [],
            "error": "Query kosong. Masukkan query Prolog, misalnya akses_terhambat(E).",
        }
    try:
        solutions = list(prolog.query(query_text))
    except Exception as exc:  # noqa: BLE001 - error Prolog dilaporkan apa adanya
        return {
            "status": "ERROR",
            "query": query_text,
            "solutions": [],
            "formatted": [],
            "error": f"{type(exc).__name__}: {exc}",
        }
    if not solutions:
        return {
            "status": "TIDAK VALID",
            "query": query_text,
            "solutions": [],
            "formatted": [],
            "error": None,
        }
    return {
        "status": "VALID",
        "query": query_text,
        "solutions": solutions,
        "formatted": [format_solution(sol) for sol in solutions],
        "error": None,
    }


# ---------------------------------------------------------------------
# FUNGSI TAMPILAN (RENDERING)
# ---------------------------------------------------------------------

def render_kb_status() -> None:
    """Tampilkan status pemuatan Knowledge Base."""
    st.subheader("Status Knowledge Base")
    if st.session_state[STATE_KB_LOADED]:
        st.success(
            f"KB berhasil dimuat dari file eksternal: {KB_PATH}"
        )
        st.caption(
            "Pemanggilan: prolog.consult('prolog_kb.pl') - "
            "25 facts, 8 rules (R1-R8), 15 predikat beraritas > 1."
        )
    else:
        st.error(
            f"KB gagal dimuat dari file eksternal: {KB_PATH}"
        )
        st.error(f"Detail error: {st.session_state[STATE_KB_ERROR]}")


def render_rule_summary() -> None:
    """Tampilkan ringkasan delapan rules yang digunakan KB."""
    st.subheader("Ringkasan Delapan Rules")
    for rule in RULE_SUMMARY:
        st.markdown(
            f"**{rule['kode']} - `{rule['nama']}`**: {rule['deskripsi']}"
        )
        st.caption(f"FOL: {rule['fol']}")


def render_result(result: dict[str, Any]) -> None:
    """Tampilkan status, binding variabel, atau pesan error hasil query."""
    status = result["status"]
    if status == "VALID":
        st.success("VALID - query terbukti, minimal satu solusi ditemukan.")
        if result["formatted"]:
            st.markdown("**Binding variabel:**")
            for index, line in enumerate(result["formatted"], start=1):
                st.markdown(f"{index}. `{line}`")
    elif status == "TIDAK VALID":
        st.warning(
            "TIDAK VALID - query valid secara sintaks, tetapi tidak ada "
            "solusi yang dapat dibuktikan dari KB."
        )
    else:
        st.error("ERROR - query gagal dieksekusi.")
        if result.get("error"):
            st.code(result["error"], language="text")


def render_query_test_module(prolog: Prolog) -> None:
    """Tampilkan delapan tombol uji inferensi wajib."""
    st.subheader("Modul Uji Inferensi (8 Query Wajib)")
    for item in QUERY_ITEMS:
        key = item["kode"]
        with st.expander(f"{item['judul']} - `{item['query']}`", expanded=False):
            st.markdown(f"**Tujuan:** {item['tujuan']}")
            st.code(item["query"], language="prolog")
            if st.button(f"UJI {key}", key=f"btn_{key}"):
                st.session_state[STATE_QUERY_RESULTS][key] = execute_query(
                    prolog, item["query"]
                )
            # Hasil tetap ditampilkan setelah rerun berkat session_state.
            if key in st.session_state[STATE_QUERY_RESULTS]:
                st.markdown(f"**Query:** `{item['query']}`")
                render_result(st.session_state[STATE_QUERY_RESULTS][key])


def render_custom_query_module(prolog: Prolog) -> None:
    """Tampilkan input teks untuk menjalankan query kustom."""
    st.subheader("Uji Query Kustom")
    custom_query = st.text_input(
        "Masukkan query Prolog",
        placeholder="Contoh: ruas_ditutup(e14). atau akses_tertutup(X, Y)",
        key="custom_query_input",
    )
    if st.button("JALANKAN QUERY KUSTOM", key="btn_custom"):
        st.session_state[STATE_CUSTOM_RESULT] = execute_query(prolog, custom_query)
    result = st.session_state[STATE_CUSTOM_RESULT]
    if result is not None:
        st.markdown(f"**Query:** `{result['query']}`")
        render_result(result)


def main() -> None:
    """Fungsi utama aplikasi Streamlit."""
    st.set_page_config(page_title="Inferensi Kebijakan FOL - Armada Damkar", layout="wide")
    init_session_state()
    st.title(APP_TITLE)

    render_kb_status()

    # Jika KB gagal dimuat, pengujian tidak dapat dilanjutkan.
    if not st.session_state[STATE_KB_LOADED]:
        st.stop()

    prolog: Prolog = st.session_state[STATE_PROLOG]
    st.markdown("---")

    tab_uji, tab_kb = st.tabs(["Uji Inferensi", "Basis Pengetahuan"])
    with tab_uji:
        render_query_test_module(prolog)
        st.markdown("---")
        render_custom_query_module(prolog)
    with tab_kb:
        render_rule_summary()
        st.markdown("**Isi file `prolog_kb.pl`:**")
        try:
            st.code(KB_PATH.read_text(encoding="utf-8"), language="prolog")
        except OSError as exc:
            st.error(f"Gagal membaca file KB: {exc}")


if __name__ == "__main__":
    main()
