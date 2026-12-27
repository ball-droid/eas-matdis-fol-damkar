% =====================================================================
% KNOWLEDGE BASE (KB) PROLOG — SISTEM INFERENSI KEBIJAKAN FOL
% Tugas Besar EAS Matematika Diskrit
%
% Topik:
%   Hambatan Akses dan Optimasi Rute Dinamis Armada Pemadam Kebakaran
%   pada Kasus Kebakaran Area Relokasi Pasar Johar.
%
% Sumber data:
%   1. Kode ETS (file prolog_kb.pl): 15 facts topologi rute.
%   2. Modul 7 (Tugas A): 10 facts relasional/terstruktur.
%   3. Brief EAS: 8 rules inferensi (R1-R8).
%
% Catatan penting:
%   - File ini HANYA berisi facts dan rules (tidak ada kode Python).
%   - Dimuat oleh aplikasi melalui `prolog.consult('prolog_kb.pl')`.
%   - Seluruh variabel (huruf kapital) pada body rule berkuantor
%     universal secara implisit (forall) di Prolog.
%   - Tanda koma (,) pada body rule adalah konjungsi (AND).
%   - KB ini menguji inferensi kebijakan dan mengidentifikasi kandidat
%     rute alternatif; KB TIDAK menjalankan algoritma shortest path dan
%     TIDAK membuktikan rute tercepat atau teraman.
%
% Perhitungan ringkas:
%   - 24 nama predikat dipakai (16 predikat dasar + 8 predikat turunan);
%     15 di antaranya beraritas > 1.
%   - 25 facts.
%   - 8 rules (R1-R8).
%   - Rantai 3 langkah: P -> Q -> R -> S
%       P: akses_terhambat(e14)
%       Q: ruas_ditutup(e14)
%       R: butuh_rute_alternatif(rute_utama)
%       S: rute_kandidat_alternatif(rute_selatan)
% =====================================================================


% ---------------------------------------------------------------------
% BAGIAN 1 — FACTS TOPOLOGI RUTE (kode ETS, F1-F15)
% ---------------------------------------------------------------------

% F1-F3: daftar ruas jalan yang dikenal KB.
ruas_jalan(e12).
ruas_jalan(e13).
ruas_jalan(e14).

% F4-F5: daftar rute yang dikenal KB.
rute(rute_utama).
rute(rute_selatan).

% F6-F8: ruas yang dilalui rute utama.
melewati(rute_utama, e12).
melewati(rute_utama, e13).
melewati(rute_utama, e14).

% F9-F11: ruas/jalan yang dilalui rute selatan.
melewati(rute_selatan, jl_haryono).
melewati(rute_selatan, jl_bugangan).
melewati(rute_selatan, jl_tirtoyoso).

% F12: rute selatan tercatat sebagai alternatif dari rute utama.
% Relasi ini hanya menyatakan status "kandidat", bukan kelayakan rute.
alternatif_dari(rute_selatan, rute_utama).

% F13-F14: ruas yang dipadati kerumunan warga.
dipadati_kerumunan(e12).
dipadati_kerumunan(e14).

% F15: ruas yang dinyatakan tidak dapat dilalui.
tidak_dapat_dilalui(e14).


% ---------------------------------------------------------------------
% BAGIAN 2 — FACTS RELASIONAL DAN TERSTRUKTUR (Modul 7, F16-F25)
% ---------------------------------------------------------------------

% F16 (Manusia): kerumunan warga di Jl. Barito, area Relokasi Pasar Johar.
kerumunan_warga(relokasi_pasar_johar, jalan_barito).

% F17 (Manusia): kepatuhan warga untuk memberi jalan dikategorikan rendah.
kepatuhan_warga(warga, rendah).

% F18 (Lingkungan): akses jalan menuju area pasar dikategorikan sempit.
akses_jalan(relokasi_pasar_johar, sempit).

% F19 (Lingkungan): parkir liar di area pasar berstatus menumpuk.
parkir_liar(relokasi_pasar_johar, menumpuk).

% F20 (Proses): penguraian massa di area pasar membutuhkan waktu lama.
penguraian_massa(relokasi_pasar_johar, lama).

% F21 (Proses): koordinasi pengawalan berstatus terpisah.
koordinasi(pengawalan, status(terpisah)).

% F22 (Manajemen): distribusi armada berisiko menumpuk pada satu jalur.
distribusi_armada(armada_damkar, risiko(menumpuk)).

% F23 (Teknologi): navigasi armada berjenis statis.
navigasi(armada_damkar, jenis(statis)).

% F24 (Teknologi): rerouting pada ruas e14 belum otomatis.
% Jarak 532 meter adalah data ruas e14 (Jl. Barito) dari data graf
% kelompok yang tercantum di Modul 7; tidak digeneralisasi ke ruas lain.
rerouting(armada_damkar, e14, status(tidak_otomatis), jarak_meter(532)).

% F25 (Infrastruktur): ruang manuver armada di area pasar terbatas.
ruang_manuver(armada_damkar, relokasi_pasar_johar, kondisi(terbatas)).


% ---------------------------------------------------------------------
% BAGIAN 3 — RULES INFERENSI (R1-R8)
% ---------------------------------------------------------------------

% R1 — Akses ruas terhambat.
% Prolog: akses_terhambat(E) :- ruas_jalan(E), dipadati_kerumunan(E).
% FOL   : forall E (ruas_jalan(E) ^ dipadati_kerumunan(E) -> akses_terhambat(E))
akses_terhambat(E) :-
    ruas_jalan(E),
    dipadati_kerumunan(E).

% R2 — Ruas terhambat yang tidak dapat dilalui dinyatakan ditutup.
% Prolog: ruas_ditutup(E) :- akses_terhambat(E), tidak_dapat_dilalui(E).
% FOL   : forall E (akses_terhambat(E) ^ tidak_dapat_dilalui(E) -> ruas_ditutup(E))
ruas_ditutup(E) :-
    akses_terhambat(E),
    tidak_dapat_dilalui(E).

% R3 — Rute yang melewati ruas tertutup membutuhkan rute alternatif.
% Prolog: butuh_rute_alternatif(R) :- rute(R), melewati(R, E), ruas_ditutup(E).
% FOL   : forall R forall E ((rute(R) ^ melewati(R, E) ^ ruas_ditutup(E))
%                                -> butuh_rute_alternatif(R))
butuh_rute_alternatif(R) :-
    rute(R),
    melewati(R, E),
    ruas_ditutup(E).

% R4 — Hubungkan kebutuhan alternatif dengan rute kandidat alternatif.
% Prolog: rute_kandidat_alternatif(A) :- butuh_rute_alternatif(R), alternatif_dari(A, R).
% FOL   : forall A forall R ((butuh_rute_alternatif(R) ^ alternatif_dari(A, R))
%                                -> rute_kandidat_alternatif(A))
%
% Catatan: R4 hanya menghasilkan KANDIDAT. Relasi alternatif_dari/2
% tidak menyimpan bobot jarak, waktu tempuh, atau status keamanan.
rute_kandidat_alternatif(A) :-
    butuh_rute_alternatif(R),
    alternatif_dari(A, R).

% R5 — Akses area pasar tertutup berdasarkan tiga kondisi relasional.
% Prolog: akses_tertutup(X, Y) :- kerumunan_warga(X, Y),
%                                   parkir_liar(X, menumpuk),
%                                   akses_jalan(X, sempit).
% FOL   : forall X forall Y ((kerumunan_warga(X, Y) ^ parkir_liar(X, menumpuk)
%                                ^ akses_jalan(X, sempit)) -> akses_tertutup(X, Y))
akses_tertutup(X, Y) :-
    kerumunan_warga(X, Y),
    parkir_liar(X, menumpuk),
    akses_jalan(X, sempit).

% R6 — Ruang manuver terbatas dan penguraian massa lama menghambat respons.
% Prolog: respons_terhambat(X, Y) :- ruang_manuver(X, Y, kondisi(terbatas)),
%                                      penguraian_massa(Y, lama).
% FOL   : forall X forall Y ((ruang_manuver(X, Y, kondisi(terbatas))
%                                ^ penguraian_massa(Y, lama))
%                               -> respons_terhambat(X, Y))
%
% R6 adalah rule kompleks yang dianalisis MGU dan resolusi di laporan.
respons_terhambat(X, Y) :-
    ruang_manuver(X, Y, kondisi(terbatas)),
    penguraian_massa(Y, lama).

% R7 — Navigasi statis dan rerouting tidak otomatis menimbulkan
%      kebutuhan rute dinamis.
% Prolog: butuh_rute_dinamis(X, Y) :- navigasi(X, jenis(statis)),
%                                       rerouting(X, Y, status(tidak_otomatis),
%                                                 jarak_meter(_)).
% FOL   : forall X forall Y forall D ((navigasi(X, jenis(statis))
%                                        ^ rerouting(X, Y, status(tidak_otomatis),
%                                                     jarak_meter(D)))
%                                       -> butuh_rute_dinamis(X, Y))
%
% Variabel anonim (_) pada jarak_meter(_) hanya mengabaikan nilai jarak
% saat pencocokan; nilai jarak tetap tersimpan di fact F24.
butuh_rute_dinamis(X, Y) :-
    navigasi(X, jenis(statis)),
    rerouting(X, Y, status(tidak_otomatis), jarak_meter(_)).

% R8 — Dasar prioritas pembukaan koridor.
% Prolog: prioritas_pembukaan_koridor(Y) :- akses_tertutup(relokasi_pasar_johar, Y),
%                                              ruang_manuver(armada_damkar,
%                                                relokasi_pasar_johar,
%                                                kondisi(terbatas)).
% FOL   : forall Y ((akses_tertutup(relokasi_pasar_johar, Y)
%                      ^ ruang_manuver(armada_damkar, relokasi_pasar_johar,
%                                       kondisi(terbatas)))
%                     -> prioritas_pembukaan_koridor(Y))
prioritas_pembukaan_koridor(Y) :-
    akses_tertutup(relokasi_pasar_johar, Y),
    ruang_manuver(armada_damkar, relokasi_pasar_johar, kondisi(terbatas)).
