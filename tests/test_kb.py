"""Pengujian Knowledge Base FOL armada pemadam kebakaran.

Semua pengujian memuat file eksternal prolog_kb.pl melalui PySwip.

Jalankan dari folder proyek:
    python -m pytest tests/test_kb.py -v
"""

import importlib.util
import re
from pathlib import Path

import pytest
from pyswip import Prolog

BASE_DIR = Path(__file__).resolve().parent.parent
KB_PATH = BASE_DIR / "prolog_kb.pl"
APP_PATH = BASE_DIR / "app_inferensi_kebijakan.py"

# Delapan query wajib beserta binding yang diharapkan.
EXPECTED_QUERIES = [
    ("Q1", "akses_terhambat(E)", [{"E": "e12"}, {"E": "e14"}]),
    ("Q2", "ruas_ditutup(E)", [{"E": "e14"}]),
    ("Q3", "butuh_rute_alternatif(R)", [{"R": "rute_utama"}]),
    ("Q4", "rute_kandidat_alternatif(A)", [{"A": "rute_selatan"}]),
    ("Q5", "akses_tertutup(X, Y)", [{"X": "relokasi_pasar_johar", "Y": "jalan_barito"}]),
    ("Q6", "respons_terhambat(X, Y)",
     [{"X": "armada_damkar", "Y": "relokasi_pasar_johar"}]),
    ("Q7", "butuh_rute_dinamis(X, Y)", [{"X": "armada_damkar", "Y": "e14"}]),
    ("Q8", "prioritas_pembukaan_koridor(Y)", [{"Y": "jalan_barito"}]),
]


@pytest.fixture(scope="module")
def prolog():
    """Muat KB sekali untuk seluruh pengujian."""
    engine = Prolog()
    engine.consult(str(KB_PATH))
    return engine


def run_query(prolog, query):
    """Jalankan query dan kembalikan semua solusi sebagai list of dict."""
    return [{key: str(value) for key, value in sol.items()} for sol in prolog.query(query)]


def load_app_module():
    """Impor modul aplikasi Streamlit tanpa menjalankan main()."""
    spec = importlib.util.spec_from_file_location("app_inferensi_kebijakan", APP_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------------
# Delapan query wajib
# ---------------------------------------------------------------------

@pytest.mark.parametrize("kode,query,expected", EXPECTED_QUERIES)
def test_eight_required_queries(prolog, kode, query, expected):
    """Delapan query wajib harus menghasilkan binding sesuai model."""
    results = run_query(prolog, query)
    assert results == expected, f"{kode} {query}: hasil {results}, diharapkan {expected}"


# ---------------------------------------------------------------------
# Rantai inferensi P -> Q -> R -> S
# ---------------------------------------------------------------------

def test_chain_step_p(prolog):
    """P: akses_terhambat(e14) terbukti dari R1."""
    assert run_query(prolog, "akses_terhambat(e14)") == [{}]


def test_chain_step_q(prolog):
    """Q: ruas_ditutup(e14) terbukti dari R2."""
    assert run_query(prolog, "ruas_ditutup(e14)") == [{}]


def test_chain_step_r(prolog):
    """R: butuh_rute_alternatif(rute_utama) terbukti dari R3."""
    assert run_query(prolog, "butuh_rute_alternatif(rute_utama)") == [{}]


def test_chain_step_s(prolog):
    """S: rute_kandidat_alternatif(rute_selatan) terbukti dari R4."""
    assert run_query(prolog, "rute_kandidat_alternatif(rute_selatan)") == [{}]


# ---------------------------------------------------------------------
# Kasus negatif
# ---------------------------------------------------------------------

def test_negative_ruas_e12_not_closed(prolog):
    """e12 dipadati kerumunan, tetapi tidak dinyatakan tidak dapat dilalui."""
    assert run_query(prolog, "ruas_ditutup(e12)") == []


def test_negative_rute_selatan_no_alternative_needed(prolog):
    """rute_selatan tidak melewati ruas tertutup sehingga tidak butuh alternatif."""
    assert run_query(prolog, "butuh_rute_alternatif(rute_selatan)") == []


def test_negative_akses_tertutup_jalan_lain(prolog):
    """akses_tertutup dengan ruas selain jalan_barito tidak boleh terbukti."""
    assert run_query(prolog, "akses_tertutup(relokasi_pasar_johar, e14)") == []


# ---------------------------------------------------------------------
# Struktur KB dan aplikasi
# ---------------------------------------------------------------------

def test_kb_has_minimum_facts_and_rules():
    """KB memuat minimal 15 facts dan minimal 8 rules berisi variabel."""
    lines = [
        line.strip()
        for line in KB_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("%")
    ]
    facts = [line for line in lines if line.endswith(".") and ":-" not in line]
    rules = [line for line in lines if ":-" in line]
    assert len(facts) >= 15, f"Jumlah facts {len(facts)} < 15"
    assert len(rules) >= 8, f"Jumlah rules {len(rules)} < 8"
    for rule in rules:
        assert re.search(r"\b[A-Z_]\w*\b", rule), f"Rule tanpa variabel: {rule}"


def test_app_consult_kb_literal():
    """Aplikasi harus memuat KB eksternal melalui prolog.consult('prolog_kb.pl')."""
    source = APP_PATH.read_text(encoding="utf-8")
    assert "prolog.consult(KB_FILENAME)" in source
    assert 'KB_FILENAME = "prolog_kb.pl"' in source


def test_app_execute_query_statuses():
    """Aplikasi membedakan VALID, TIDAK VALID, dan ERROR."""
    app = load_app_module()
    engine = Prolog()
    engine.consult(str(KB_PATH))

    valid = app.execute_query(engine, "ruas_ditutup(E)")
    assert valid["status"] == "VALID"
    assert valid["formatted"] == ["E = e14"]

    tidak_valid = app.execute_query(engine, "ruas_ditutup(e12)")
    assert tidak_valid["status"] == "TIDAK VALID"
    assert tidak_valid["solutions"] == []

    error = app.execute_query(engine, "maybelewati(e12, e14")
    assert error["status"] == "ERROR"
    assert error["error"]
