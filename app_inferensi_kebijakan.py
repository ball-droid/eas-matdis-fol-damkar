# =====================================================================
# APLIKASI INFERENSI KEBIJAKAN BERBASIS FIRST-ORDER LOGIC (FOL)
# Tugas Besar EAS Matematika Diskrit
#
# Topik:
#   Hambatan Akses dan Optimasi Rute Dinamis Armada Pemadam Kebakaran
#   pada Kasus Kebakaran Area Relokasi Pasar Johar.
#
# Cara menjalankan:
#   1. Pastikan SWI-Prolog terpasang dan perintah swipl ada di PATH.
#   2. pip install -r requirements.txt
#   3. streamlit run app_inferensi_kebijakan.py
#
# Catatan:
#   - Facts dan rules ada di file terpisah prolog_kb.pl dan dimuat dengan
#     prolog.consult('prolog_kb.pl').
#   - Objek Prolog disimpan di st.session_state agar KB tidak dimuat ulang
#     setiap kali tombol ditekan.
#   - KB hanya mengidentifikasi kandidat rute alternatif, bukan rute
#     tercepat atau teraman.
# =====================================================================

from pathlib import Path

import streamlit as st
from pyswip import Prolog

# ---------------------------------------------------------------------
# KONSTANTA
# ---------------------------------------------------------------------

KB_FILENAME = "prolog_kb.pl"
BASE_DIR = Path(__file__).resolve().parent
KB_PATH = BASE_DIR / KB_FILENAME

APP_TITLE = (
    "Analisis Inferensi Kebijakan Isu Hambatan Akses dan Optimasi Rute "
    "Dinamis Armada Pemadam Kebakaran pada Kasus Kebakaran Area "
    "Relokasi Pasar Johar"
)

# Ringkasan delapan rules untuk ditampilkan di tab Basis Pengetahuan.
# Ini hanya teks tampilan; aturan yang sebenarnya ada di prolog_kb.pl.
# Format: (kode, nama_predikat, deskripsi, formulasi_fol)
RULE_SUMMARY = [
    ("R1", "akses_terhambat/1",
     "Ruas jalan yang dipadati kerumunan dinyatakan aksesnya terhambat.",
     "forall E ((ruas_jalan(E) ^ dipadati_kerumunan(E)) -> akses_terhambat(E))"),
    ("R2", "ruas_ditutup/1",
     "Ruas yang aksesnya terhambat dan tidak dapat dilalui dinyatakan ditutup.",
     "forall E ((akses_terhambat(E) ^ tidak_dapat_dilalui(E)) -> ruas_ditutup(E))"),
    ("R3", "butuh_rute_alternatif/1",
     "Rute yang melewati ruas tertutup membutuhkan rute alternatif.",
     "forall R forall E ((rute(R) ^ melewati(R, E) ^ ruas_ditutup(E)) "
     "-> butuh_rute_alternatif(R))"),
    ("R4", "rute_kandidat_alternatif/1",
     "Rute yang berelasi alternatif_dari rute yang membutuhkan alternatif "
     "menjadi kandidat rute alternatif.",
     "forall A forall R ((butuh_rute_alternatif(R) ^ alternatif_dari(A, R)) "
     "-> rute_kandidat_alternatif(A))"),
    ("R5", "akses_tertutup/2",
     "Akses area pasar tertutup bila ada kerumunan warga, parkir liar "
     "menumpuk, dan akses jalan sempit.",
     "forall X forall Y ((kerumunan_warga(X, Y) ^ parkir_liar(X, menumpuk) "
     "^ akses_jalan(X, sempit)) -> akses_tertutup(X, Y))"),
    ("R6", "respons_terhambat/2",
     "Ruang manuver terbatas dan penguraian massa lama menghambat respons armada.",
     "forall X forall Y ((ruang_manuver(X, Y, kondisi(terbatas)) "
     "^ penguraian_massa(Y, lama)) -> respons_terhambat(X, Y))"),
    ("R7", "butuh_rute_dinamis/2",
     "Navigasi statis dan rerouting tidak otomatis menimbulkan kebutuhan rute dinamis.",
     "forall X forall Y forall D ((navigasi(X, jenis(statis)) ^ "
     "rerouting(X, Y, status(tidak_otomatis), jarak_meter(D))) "
     "-> butuh_rute_dinamis(X, Y))"),
    ("R8", "prioritas_pembukaan_koridor/1",
     "Akses tertutup pada area pasar dan ruang manuver terbatas menjadi "
     "dasar prioritas pembukaan koridor.",
     "forall Y ((akses_tertutup(relokasi_pasar_johar, Y) ^ "
     "ruang_manuver(armada_damkar, relokasi_pasar_johar, kondisi(terbatas))) "
     "-> prioritas_pembukaan_koridor(Y))"),
]

# Delapan query wajib yang diuji lewat tombol terpisah.
# Format: (kode, judul, query_prolog, tujuan)
QUERY_ITEMS = [
    ("Q1", "Q1 - Akses ruas terhambat", "akses_terhambat(E)",
     "Menguji R1: ruas jalan mana yang aksesnya terhambat karena "
     "dipadati kerumunan?"),
    ("Q2", "Q2 - Ruas jalan ditutup", "ruas_ditutup(E)",
     "Menguji R2: ruas mana yang aksesnya terhambat dan tidak dapat "
     "dilalui sehingga dinyatakan ditutup?"),
    ("Q3", "Q3 - Rute butuh alternatif", "butuh_rute_alternatif(R)",
     "Menguji R3: rute mana yang melewati ruas tertutup sehingga "
     "membutuhkan rute alternatif?"),
    ("Q4", "Q4 - Kandidat rute alternatif", "rute_kandidat_alternatif(A)",
     "Menguji R4: rute mana yang menjadi kandidat alternatif "
     "(bukan bukti rute tercepat/teraman)?"),
    ("Q5", "Q5 - Akses area tertutup", "akses_tertutup(X, Y)",
     "Menguji R5: lokasi dan jalan mana yang aksesnya tertutup karena "
     "kerumunan, parkir liar menumpuk, dan akses sempit?"),
    ("Q6", "Q6 - Respons armada terhambat", "respons_terhambat(X, Y)",
     "Menguji R6: armada dan lokasi mana yang responsnya terhambat "
     "karena ruang manuver terbatas dan penguraian massa lama?"),
    ("Q7", "Q7 - Kebutuhan rute dinamis", "butuh_rute_dinamis(X, Y)",
     "Menguji R7: armada dan ruas mana yang membutuhkan rute dinamis "
     "karena navigasi statis dan rerouting tidak otomatis?"),
    ("Q8", "Q8 - Prioritas pembukaan koridor", "prioritas_pembukaan_koridor(Y)",
     "Menguji R8: jalan mana yang menjadi prioritas pembukaan koridor?"),
]


# ---------------------------------------------------------------------
# MEMUAT KNOWLEDGE BASE
# ---------------------------------------------------------------------

def load_knowledge_base():
    """Muat SWI-Prolog lalu consult prolog_kb.pl.

    Mengembalikan (prolog, error). Jika berhasil, error bernilai None.
    """
    try:
        if not KB_PATH.exists():
            return None, f"File Knowledge Base tidak ditemukan: {KB_PATH}"
        prolog = Prolog()
        # Arahkan direktori kerja SWI-Prolog ke folder aplikasi supaya
        # prolog.consult('prolog_kb.pl') tetap menemukan file walaupun
        # aplikasi dijalankan dari folder lain.
        list(prolog.query(f"working_directory(_, '{BASE_DIR.as_posix()}')"))
        prolog.consult(KB_FILENAME)
        return prolog, None
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


def init_session_state():
    """Siapkan st.session_state satu kali per sesi.

    Objek Prolog hanya dibuat saat belum ada di session_state sehingga
    KB tidak dimuat ulang setiap tombol ditekan.
    """
    if "kb_loaded" not in st.session_state:
        prolog, error = load_knowledge_base()
        st.session_state["prolog"] = prolog
        st.session_state["kb_loaded"] = prolog is not None
        st.session_state["kb_error"] = error
    if "query_results" not in st.session_state:
        st.session_state["query_results"] = {}
    if "custom_result" not in st.session_state:
        st.session_state["custom_result"] = None


# ---------------------------------------------------------------------
# MENJALANKAN QUERY
# ---------------------------------------------------------------------

def format_value(value):
    """Ubah nilai binding PySwip menjadi string yang mudah dibaca."""
    if isinstance(value, list):
        return "[" + ", ".join(format_value(item) for item in value) + "]"
    return str(value)


def format_solution(solution):
    """Format satu solusi, misalnya 'X = armada_damkar, Y = ...'."""
    if not solution:
        # Query proposisional (tanpa variabel) mengembalikan dict kosong.
        return "(tanpa binding variabel - proposisi terbukti benar)"
    return ", ".join(f"{nama} = {format_value(nilai)}" for nama, nilai in solution.items())


def execute_query(prolog, query_text):
    """Jalankan satu query Prolog dan tentukan status hasilnya.

    Status:
      VALID       : query berhasil dan menghasilkan minimal satu solusi
      TIDAK VALID : query benar secara sintaks tetapi tidak punya solusi
      ERROR       : query gagal dieksekusi (sintaks salah, predikat tidak
                     dikenal, atau query kosong)
    """
    query_text = query_text.strip().rstrip(".")
    result = {
        "status": "ERROR",
        "query": query_text,
        "solutions": [],
        "formatted": [],
        "error": None,
    }
    if not query_text:
        result["error"] = "Query kosong. Masukkan query Prolog, misalnya akses_terhambat(E)."
        return result
    try:
        solutions = list(prolog.query(query_text))
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
        return result
    if not solutions:
        result["status"] = "TIDAK VALID"
        return result
    result["status"] = "VALID"
    result["solutions"] = solutions
    result["formatted"] = [format_solution(sol) for sol in solutions]
    return result


# ---------------------------------------------------------------------
# TAMPILAN
# ---------------------------------------------------------------------

def render_kb_status():
    """Tampilkan status pemuatan Knowledge Base."""
    st.subheader("Status Knowledge Base")
    if st.session_state["kb_loaded"]:
        st.markdown(f"Status KB: berhasil dimuat dari file eksternal: {KB_PATH}")
        st.markdown(
            "Pemanggilan: prolog.consult('prolog_kb.pl'). "
            "Isi: 25 facts, 8 rules (R1-R8), 15 predikat beraritas > 1."
        )
    else:
        st.markdown(f"Status KB: gagal dimuat dari file eksternal: {KB_PATH}")
        st.text(st.session_state["kb_error"])


def render_rule_summary():
    """Tampilkan ringkasan delapan rules yang digunakan KB."""
    st.subheader("Ringkasan Delapan Rules")
    for kode, nama, deskripsi, fol in RULE_SUMMARY:
        st.markdown(f"{kode} - {nama}: {deskripsi}")
        st.markdown(f"FOL: {fol}")


def render_result(result):
    """Tampilkan status, binding variabel, atau pesan error hasil query."""
    if result["status"] == "VALID":
        st.markdown("Status: VALID. Query terbukti dan menghasilkan minimal satu solusi.")
        if result["formatted"]:
            st.markdown("Binding variabel:")
            for nomor, baris in enumerate(result["formatted"], start=1):
                st.markdown(f"{nomor}. {baris}")
    elif result["status"] == "TIDAK VALID":
        st.markdown(
            "Status: TIDAK VALID. Query valid secara sintaks, tetapi tidak ada "
            "solusi yang dapat dibuktikan dari KB."
        )
    else:
        st.markdown("Status: ERROR. Query gagal dieksekusi.")
        if result["error"]:
            st.text(result["error"])


def render_query_test_module(prolog):
    """Tampilkan delapan tombol uji inferensi wajib."""
    st.subheader("Modul Uji Inferensi (8 Query Wajib)")
    for kode, judul, query, tujuan in QUERY_ITEMS:
        with st.expander(f"{judul} - {query}", expanded=False):
            st.markdown(f"Tujuan: {tujuan}")
            st.code(query, language=None)
            if st.button(f"UJI {kode}", key=f"btn_{kode}"):
                st.session_state["query_results"][kode] = execute_query(prolog, query)
            # Hasil tetap tampil setelah rerun karena disimpan di session_state.
            if kode in st.session_state["query_results"]:
                st.markdown(f"Query: {query}")
                render_result(st.session_state["query_results"][kode])


def render_custom_query_module(prolog):
    """Tampilkan input teks untuk menjalankan query kustom."""
    st.subheader("Uji Query Kustom")
    custom_query = st.text_input(
        "Masukkan query Prolog",
        placeholder="Contoh: ruas_ditutup(e14). atau akses_tertutup(X, Y)",
        key="custom_query_input",
    )
    if st.button("JALANKAN QUERY KUSTOM", key="btn_custom"):
        st.session_state["custom_result"] = execute_query(prolog, custom_query)
    result = st.session_state["custom_result"]
    if result is not None:
        st.markdown(f"Query: {result['query']}")
        render_result(result)


def main():
    """Fungsi utama aplikasi Streamlit."""
    st.set_page_config(page_title="Inferensi Kebijakan FOL - Armada Damkar", layout="wide")
    init_session_state()
    st.title(APP_TITLE)

    render_kb_status()

    # Jika KB gagal dimuat, pengujian tidak dapat dilanjutkan.
    if not st.session_state["kb_loaded"]:
        st.stop()

    prolog = st.session_state["prolog"]
    st.markdown("---")

    tab_uji, tab_kb = st.tabs(["Uji Inferensi", "Basis Pengetahuan"])
    with tab_uji:
        render_query_test_module(prolog)
        st.markdown("---")
        render_custom_query_module(prolog)
    with tab_kb:
        render_rule_summary()
        st.markdown("Isi file prolog_kb.pl:")
        try:
            st.code(KB_PATH.read_text(encoding="utf-8"), language=None)
        except OSError as exc:
            st.markdown(f"Status: ERROR. Gagal membaca file KB: {exc}")


if __name__ == "__main__":
    main()
