from pypdf import PdfReader
from render_pdf import html_to_pdf


def make_map_table(rows):
    body = []
    for r in rows:
        body.append(
            f"<tr>"
            f"<td style='width:8%; text-align:center;'>{r[0]}</td>"
            f"<td style='width:18%;'><strong>{r[1]}</strong></td>"
            f"<td style='width:34%;'>{r[2]}</td>"
            f"<td style='width:16%;'>{r[3]}</td>"
            f"<td style='width:17%;'>{r[4]}</td>"
            f"<td style='width:7%; text-align:center;'><strong>{r[5]}</strong></td>"
            f"</tr>"
        )
    return (
        "<table>"
        "<thead><tr>"
        "<th>Hal.</th><th>Judul / Topik</th><th>Konsep Penting</th>"
        "<th>Rumus / Kriteria</th><th>Gambar / Tabel / Grafik</th><th>Jml Soal</th>"
        "</tr></thead>"
        f"<tbody>{''.join(body)}</tbody></table>"
    )


doc1 = [
    ("1", "Judul: Unbalance Mass", "Pengenalan topik ketakseimbangan massa pada peralatan berputar (rotating machinery).", "—", "Slide judul", "1"),
    ("2", "Definisi Balance", "Distribusi massa seragam (uniform distribution mass); sumbu poros (shaft axis) segaris dengan sumbu utama inersia (principal axis).", "—", "Diagram poros dan sumbu utama", "1"),
    ("3", "Ketakseimbangan (Unbalance)", "Massa tak seimbang m pada radius r di luar sumbu putar; pusat massa M bergeser sejauh eksentrisitas e dari sumbu putar.", "U = m·r = M·e (gr·mm; kg·µm)", "Ilustrasi piringan bermassa m, r dan M, e", "2"),
    ("4", "Gaya Sentrifugal", "Rotor berputar pada kecepatan sudut ω menghasilkan gaya sentrifugal radial keluar (tegak lurus sumbu putar) yang memicu getaran.", "F = m·r·ω² = M·e·ω² (N)", "Tiga diagram vektor gaya sentrifugal pada piringan", "2"),
    ("5", "3 Jenis Ketakseimbangan", "Statik (gaya searah), Kopel (dua massa sama besar berlawanan 180° beda bidang), dan Dinamik (kombinasi statik + kopel).", "—", "Skema 3 jenis unbalance dua piringan", "2"),
    ("6", "Shaft Axis vs Principal Axis", "Pada unbalance kopel/dinamik, principal axis menyilang shaft axis di titik pusat gravitasi (Center of Gravity).", "—", "Diagram silinder 3D Shaft Axis vs Principal Axis", "1"),
    ("7", "7 Klasifikasi Cara Penyeimbangan", "Menurut tempat, macam unbalance, massa coba, jumlah pemutaran, jumlah bidang, kecepatan poros, dan penggunaan sudut fasa.", "—", "Daftar 7 klasifikasi", "1"),
    ("8", "Berdasarkan Tempat Penyeimbangan", "In-situ / site / field balancing (di lapangan langsung) vs In-shop balancing (di bengkel dengan mesin penyeimbang).", "—", "Teks klasifikasi tempat", "1"),
    ("9", "Mesin Penyeimbang Bengkel", "Konfigurasi fisik mesin penyeimbang: alas presisi, pedestal penopang, penggerak sabuk, inverter kecepatan, layar monitor.", "—", "Foto mesin penyeimbang", "1"),
    ("10", "Skema Instrumentasi Balancing", "Sensor/probe vibrasi, amplifier penguat sinyal, sensor speed & phase (referensi fasa), dan unit processor/display.", "—", "Diagram blok sistem pengukuran vibrasi & fasa", "1"),
    ("11", "Penyeimbangan Statik vs Dinamik", "Penyeimbangan statik dilakukan saat rotor diam; penyeimbangan dinamik dilakukan saat rotor dalam keadaan berputar.", "—", "Teks klasifikasi macam", "1"),
    ("12", "Penyeimbangan Langsung vs Trial Mass", "Penyeimbangan langsung tanpa massa coba vs metode dengan massa coba (trial mass) untuk memperoleh koefisien pengaruh.", "—", "Teks klasifikasi massa coba", "1"),
    ("13", "Berdasarkan Jumlah Bidang", "Single-plane balancing (1 bidang), two-plane balancing (2 bidang), dan multi-plane balancing (banyak bidang).", "—", "Teks klasifikasi bidang", "1"),
    ("14", "Kriteria Rasio L/D Pemilihan Bidang", "L/D < 0,5: single plane; 0,5 < L/D < 2: single plane (≤150 rpm), 2 plane u/ mesin cepat (coba 1 plane dahulu); L/D > 2: two plane.", "Rasio geometri L/D", "Tiga ilustrasi rotor & tabel prosedur L/D", "2"),
    ("15", "Grafik ISO Balance Quality Grades", "Permissible residual specific unbalance e_per (g·mm/kg) terhadap service speed n (r/min) untuk kelas G 0,16 s.d. G 4000.", "G = e_per·ω / 1000 (mm/s)", "Grafik log-log ISO kelas kualitas G", "2"),
]

doc2 = [
    ("1", "Cover Tribologi TMP", "Ruang lingkup mata kuliah: Friction, Wear, Lubrication, mekanisme kegagalan, condition monitoring, strategi maintenance.", "—", "Cover presentasi", "1"),
    ("2 (P.03)", "Definisi & 3 Unsur Tribologi", "Asal kata Yunani 'tribos' (menggosok); interaksi permukaan kontak bergerak relatif; sinergi Friction, Wear, Lubrication.", "—", "Diagram Venn 3 lingkaran", "1"),
    ("3 (P.04)", "Urgensi & Sejarah Tribologi", "4 dampak (efisiensi energi, umur komponen, keandalan/keselamatan, biaya/downtime); sejarah 3500 SM s.d. Laporan Jost 1966.", "—", "Ilustrasi Mesir Kuno & abad pertengahan", "1"),
    ("4 (P.05)", "Cara Kerja Sistem Tribologi", "Input operasi (load, speed, temp) → kondisi sistem (material, roughness, lubricant) → output (friction, heat, wear, energy loss).", "—", "Diagram alir input-kondisi-output", "1"),
    ("5 (P.06a)", "Friksi Sliding & Rolling", "Penyebab adhesi mikroskopik (bukit-lembah/asperity); kebutuhan high friction, low friction, dan constant friction (rem/kopling).", "—", "Skema Friksi Sliding & Rolling", "1"),
    ("6 (P.06b)", "Jenis Gesekan & Model Kering", "Static, kinetic/sliding, rolling, lubricated friction; perbandingan gaya gesek terhadap gaya normal; gesekan berguna vs merugikan.", "μ = F_r / F_n", "Diagram vektor F_n dan F_r", "1"),
    ("7 (P.07)", "Wear & Faktor Pengaruh", "Kehilangan material bertahap; 5 faktor (load, speed, material, lubrication, environment); dampak (clearance, energi, noise, failure).", "—", "Tabel dampak keausan", "1"),
    ("8 (P.08)", "5 Mekanisme Keausan", "Abrasive (groove/scratch), Adhesive (smearing/scoring), Surface fatigue (pitting/spalling), Corrosive, Erosive (pit/crater).", "—", "Diagram micro-effects 4 mekanisme", "2"),
    ("9 (P.09)", "6 Fungsi Utama Pelumas", "Mengurangi friction, mengendalikan wear, membuang panas, proteksi korosi, cleaning & transport debris, sealing & damping.", "—", "6 blok fungsi pelumas", "1"),
    ("10 (P.10)", "Jenis Pelumas & Base Oil", "Oil, Grease (base oil+thickener+additives), Solid (graphite, MoS2, PTFE), Gases (udara, N2, He); Base oil Mineral vs Synthetic.", "—", "Bagan klasifikasi cutting/lubricating fluids", "1"),
    ("11 (P.11)", "7 Karakteristik Pelumas", "Viscosity, Viscosity Index (VI), Density, Flash point, Pour point, Oxidation stability (sludge/varnish/acid), Additives (AW/EP).", "—", "Tabel 7 sifat pelumas", "1"),
    ("12 (P.12)", "Kurva Stribeck & Rezim Pelumasan", "Parameter ηN/p_av & ZN/P; Boundary, Mixed, Hydrodynamic/Full-film; peran aditif AW/EP pada zona boundary & start/stop.", "Parameter = ηN/p_av = ZN/P", "Dua grafik Kurva Stribeck (gesek, film, wear)", "2"),
    ("13 (P.13)", "Aplikasi Tribologi Industri", "Bearing, Gearbox (scuffing/EP), Sliding surface (stick-slip), Compressor, Hydraulic system (transmisi daya + pelumasan).", "—", "Gambar bearing, kompresor, silinder hidrolik", "1"),
    ("14 (P.14)", "Bearing: Komponen & Jenis", "Rolling vs Sliding bearing; komponen: inner ring, outer ring, rolling element (ball/roller), cage/separator, lubricant.", "—", "Potongan penampang ball bearing", "1"),
    ("15 (P.15)", "Tribologi Gear, Piston, Compressor", "Gear (rolling+sliding; pitting, scuffing, backlash); Piston-cylinder (reciprocating; ring wear); Compressor & hydraulic.", "—", "Gambar helical gear, piston, camshaft", "1"),
    ("16 (P.16)", "7 Mode Kegagalan Pelumasan", "Under-lubrication, Over-lubrication (churning/panas), Wrong viscosity, Wrong lubricant, Particle contamination, Water ingress, Oxidation.", "—", "Tabel 7 lubrication failure", "1"),
    ("17 (P.17)", "Failure Mode Table Tribologi", "Pemetaan Component/Function → Failure Mode → Possible Cause → Failure Effect/Indicator untuk 7 kegagalan pelumasan.", "—", "Tabel FMEA pelumasan", "1"),
    ("18 (P.18)", "Inspection & Condition Monitoring", "4 pilar: Visual (sight glass), Temperature (IR/thermocouple), Vibration & noise (analyzer), Oil condition (lab/particle counter).", "—", "4 modul monitoring", "1"),
    ("19 (P.19)", "Monitoring Temperatur & Vibrasi", "Konsistensi titik ukur, arah, load, speed; tren abnormal wajib diverifikasi terhadap misalignment/overload sebelum vonis pelumas.", "—", "Grafik ilustrasi trend waktu operasi", "1"),
    ("20 (P.20)", "Oil Condition Monitoring & Sampling", "ASTM D445 (kinematic viscosity), ASTM D6304 (Karl Fischer water), ISO 4406 (particles), wear debris/oxidation; sampling representatif.", "—", "4 standar uji lab oli", "1"),
    ("21 (P.21)", "5 Strategi Maintenance Tribologi", "Reactive/RTF, Preventive (PM), Predictive (CBM), Corrective, Proactive; pemilihan berdasarkan criticality, detectability, safety, biaya.", "—", "Tabel 5 strategi maintenance", "1"),
    ("22 (P.22)", "Maintenance Plan Tribologi", "Task, Method, Interval, Acceptance Criteria, Action untuk Bearing housing, Bearing, Rotating equipment, Grease point, Gearbox/hydraulic.", "—", "Tabel Maintenance Plan 6 kolom", "1"),
    ("23 (P.23)", "Lubrication Schedule Motor & 5R", "Titik DE & NDE; prinsip 5R; aturan SKF: kenaikan 15°C di atas 70°C memendekkan interval grease menjadi setengahnya.", "ΔT = +15°C (>70°C) → Interval × 0,5", "Daftar 5R & data relubrikasi", "1"),
    ("24 (P.24)", "Mini Case Study: Bearing Overheating", "Motor 220 kW 1405 rpm + pompa Q=1950 m³/h; DE bearing 62→88°C (45 mnt), vibrasi 2,1→6,0 mm/s, high-pitched noise, grease gelap.", "—", "Skematik pompa-kopling-motor", "1"),
    ("25 (P.25)", "5 Langkah Diagnosis & Prevention", "1. Amankan (LOTO), 2. Verifikasi data, 3. Inspeksi pelumasan, 4. Cek penyebab lain, 5. Tindakan & 5 rekomendasi pencegahan.", "—", "Tabel 5 langkah diagnosis", "1"),
    ("26–27 (P.26,28)", "Kesimpulan & Referensi Tribologi", "Sintesis tribologi, indikator kegagalan, baseline monitoring, dan rujukan standar (ASM Vol.10 & 18, Bhushan, Hutchings, Neale, Stolarski).", "—", "Foto roda gigi & daftar pustaka", "1"),
]

doc3 = [
    ("1–3", "Cover, Outline & Kerangka Sistem", "Alur 6 tahap: Masalah → Akar Penyebab → Solusi ICML 55.1 → Pembuktian PdM → Pelaksana TPM → Evaluasi KPI/OEE/PDCA.", "—", "Diagram alir 6 tahap", "1"),
    ("4–6", "Pengertian, Kategori & 6 Fungsi", "Pelumas cair, semi-padat, padat; 6 fungsi utama; komposisi oli mesin 80–95% base stock dan ~5% aditif.", "80–95% base stock; ~5% aditif", "Foto oli pada gear & piston", "1"),
    ("7", "Kurva Stribeck & Bilangan Hersey", "Koefisien gesek vs ZN/P; Zona 1 (Boundary), Zona 2 (Mixed-film tidak stabil), Zona 3 (Hidrodinamik film penuh).", "Bilangan Hersey = ZN/P", "Grafik Kurva Stribeck", "1"),
    ("8", "Sifat Kunci Pelumas bagi Perawatan", "Viskositas, VI (40°C–100°C), Pour point, TAN (asam naik = tua), TBN (basa turun = aditif habis), aditif EP/AW.", "—", "Tabel 6 sifat kunci", "1"),
    ("9", "Struktur, Komposisi & Degradasi Grease", "65–95% base oil, 5–35% thickener, 0–15% aditif; struktur spons; degradasi NLGI 2→3–4 & bleed turun ~60%; keterbatasan ISO 281.", "65–95% / 5–35% / 0–15%", "Foto SEM grease sabun litium", "2"),
    ("10", "Urgensi Global Pelumasan", "23% energi global di kontak tribologis (20% gesek + 3% aus); hemat 18–40% (8–15 th); ±80% gagal mekanis krn aus; 36% bearing krn pelumas; 10–20% capai umur desain.", "—", "Infografis 4 statistik utama", "2"),
    ("11", "4 Akar Masalah Pelumasan", "Pelumas salah (ISO 3448/NLGI), Takaran & interval salah (ICML 55.1 El.4), Kontaminasi (ISO 4406), Degradasi (ASTM D6224).", "—", "Foto retak aksial raceway gearbox", "1"),
    ("12", "Distribusi Gagal Bearing & Tabel 4-4", "Poor lubrication 36% + Contamination 14% = 50% (Fatigue 34%, Poor install 16%); rantai bearing seizure & tindakan proaktif.", "—", "Tabel persentase & Tabel 4-4", "2"),
    ("13", "Bukti Kerusakan Grease & Spalling", "AFM grease baru (serat utuh) vs tergeser (serat hancur); akhir rantai kegagalan berupa spalling pada inner ring raceway.", "—", "Foto AFM grease & spalling raceway", "1"),
    ("14–15", "Standar ICML 55.1 & 12 Elemen", "ICML 55.0–55.3 (2019), selaras ISO 55001, 7 klausul, 12 elemen rencana pelumasan (Keterampilan s.d. Manajemen).", "—", "Tabel standar pendukung & 12 elemen", "2"),
    ("16", "Kelas Viskositas ISO 3448", "Viskositas kinematik pada 40°C (cSt), toleransi ±10%, tiap kelas ~50% lebih kental; Tabel 2 plain bearing rpm vs suhu.", "Rentang = VG ± 10%", "Tabel ISO VG 22–680 & Tabel 2", "2"),
    ("17", "Kelas NLGI & Uji ASTM D217", "Aduk 60x, kerucut jatuh pada 25°C selama 5 detik (0,1 mm); skala 000 (445–475) s.d. 6 (85–115); NLGI 2 = 265–295.", "—", "Tabel 9 kelas NLGI", "2"),
    ("18", "Elemen 5 & 9: 5S, Handling & Limbah", "5S (Seiri, Seiton, Seiso, Seiketsu, Shitsuke); label warna, 1 alat/jenis, desiccant breather, drain valve, FIFO, limbah resmi.", "—", "Tabel 5S penerapan perawatan", "1"),
    ("19", "Elemen 4: Interval & Takaran Relubrikasi", "ExxonMobil (2009): bola radial 1x, rol silindris 5x, thrust 10x; +10°C >65°C oksidasi 2x; 120°C 10x; Taguchi Celik (interval Δ=0,257); zona re-grease 180°–270°.", "+10°C (>65°C) → laju oksidasi 2×", "Diagram zona re-grease journal bearing", "2"),
    ("20", "Elemen 7 & 11: Kode ISO 4406", "3 angka partikel/mL (≥4/≥6/≥14 µm), mis. 19/16/13; naik 1 angka = partikel 2× lipat; batas waspada (+0/+1) & alarm (+2/+3).", "Δkode = +n → partikel × 2ⁿ", "Tabel kode ISO 4406 (11–24)", "2"),
    ("21", "SOP Pelumasan 6 Langkah & CIL", "Identifikasi → Bersihkan → Isi sesuai takaran → Flushing 10–30 mnt → Inspeksi → Catat CIL/CMMS; 4 pertanyaan CIL.", "—", "Diagram 6 langkah SOP", "1"),
    ("22 (S.23)", "Kurva P-F & Interval Inspeksi", "Baseline → Point P → Alert Limit → Point F → Total Failure; interval ≤ ½ P-F (alarm: ⅓–¼ P-F); grafik konduktivitas oli.", "T_insp ≤ 0,5 × Interval P-F", "Tabel 2-1 P-F & Grafik konduktivitas", "2"),
    ("23 (S.24)", "Pemilihan Teknologi PT&I (Tabel 6-7)", "Pemetaan mode kegagalan ke teknologi primer & sekunder serta interval P-F (Lubrication deterioration → Oil analysis + vibrasi).", "—", "Tabel 6-7 PT&I Technology Selection", "1"),
    ("24–26 (S.25–27)", "ASTM D6224, Sensor Online & Basis Kondisi", "6 parameter ASTM D6224; sensor WearSens (konduktivitas → debris/asam; permitivitas → kadar air/aditif); ganti oli berbasis kondisi (§4.1); ML akurasi film 99,25%.", "—", "Grafik permitivitas vs air & foto WearSens", "2"),
    ("27–29 (S.28–30)", "TPM, Jishu Hozen & Peran Personel", "4 keterampilan operator; 7 langkah Jishu Hozen (langkah 2 & 3 inti CIL); peran 5 fungsi; fuguai (tag merah operator vs tag putih teknisi).", "—", "Tabel 4 skill, 7 langkah JH, daftar peran", "2"),
    ("30–33 (S.31–34)", "KPI Leading/Lagging, OEE & PDCA", "Leading vs Lagging KPI; target PM >90%, PdM >95%, WO plan >70%, darurat <10%, MTBF, MTTR, PT&I >2×; OEE = A×P×Q & Six Big Losses; PDCA Klausul 7.", "OEE = A×P×Q; MTBF; MTTR", "Tabel 11-2, KPI, Six Big Losses, PDCA", "2"),
    ("34–36 (S.35–37)", "Studi Kasus Bearing 7210 Torsion Shaft", "650 rpm, 50°C, Fr=686,7 N, Fa=73,6 N, Cr=39.000 N; teoritis 868 hari vs aktual 657 hari (-24,3%); interval 612 vs 3.000 jam; takaran 9 vs 30 g.", "L_h = (10⁶/(60n))·(C/P)³; t_fR = 0,5·t_fG", "Tabel teoritis vs lapangan & analisis ICML", "2"),
    ("37–44 (S.38–44)", "Kesimpulan, Pustaka & Evaluasi", "Sintesis 6 pilar sistem pelumasan, rujukan standar/jurnal, serta evaluasi pemahaman dasar.", "—", "Ringkasan 6 blok & latihan", "1"),
]

doc4 = [
    ("1–4", "Cover, Sejarah, Piping vs Pipeline", "Piping (di dalam plant, kompleks, aboveground) vs Pipeline (transmisi jarak jauh, lurus, buried/subsea).", "—", "Foto jaringan piping & penggalian pipeline", "2"),
    ("5–6", "Aplikasi Industri & Kode ASME B31", "Piping: ASME B31.1 (Power), B31.3 (Process), B31.9 (Building); Pipeline: B31.4 (Liquid), B31.8 (Gas), AWWA (Waterworks).", "—", "Foto pembangkit, kilang, pipa transmisi", "2"),
    ("7–8", "4 Urgensi Komponen Perpipaan", "Pressure containment & safety; Flow control & isolation (blowdown); Stress & load support (primer & termal); Degradation & surge protection (PRV, CP).", "—", "Foto vessel, pompa, pipe support, PRV", "2"),
    ("9–10", "Parameter Operasi & Failure Mechanism", "Pressure (hoop stress), Temp (CUI), Flow/Velocity (erosi, dead leg, pulsasi), Fluida (CO2/H2S/pH); alur Cause → Mode → Effect.", "—", "Bagan 4 parameter & tabel Cause-Mode-Effect", "2"),
    ("11–13", "7 Komponen, Diagram P&ID & FMEA", "Pipe, Elbow (extrados), Tee, Flange, Gasket, Support, Expansion joint; diagram T-101→V-201; FMEA 5 komponen kritis.", "—", "Diagram piping T-101→V-201 & Tabel FMEA", "2"),
    ("14–15", "Metode NDE, Smart Pigs & Uji Tekan", "VT, UT, RT, MT, PT; In-Line Inspection (Smart Pigs MFL/UT); Hydrostatic test (1,25–1,5× DP) & Pneumatic test.", "P_test = (1,25–1,5) × P_desain", "Foto UT, RT, MT, Smart Pig, Hydrotest", "2"),
    ("16–17", "Indikator Normal/Abnormal & Keputusan", "5 indikator normal vs abnormal; 4 keputusan: FFS (ASME B31G/API 579), MAOP Derating, Repair Selection, RBI & PDCA Integrity.", "—", "Tabel Normal/Abnormal & PDCA Integrity", "2"),
    ("18–19", "Strategi Maintenance RCM Perpipaan", "CBM+Proactive (korosi, erosi, CUI); Proactive+CBM (fatigue); PM bila age-related; Planned vs Emergency Corrective; API 570/574/583, ASME PCC-1/2.", "—", "Dua tabel strategi maintenance RCM", "2"),
    ("20–21", "Maintenance Plan & Hitung CR/RL", "CML pada UT mapping; 5 langkah tindak lanjut; hitung CR, Remaining Life (RL), dan proyeksi tebal UT berikutnya.", "CR = (t₁-t₂)/Δt; RL = (t_act-t_req)/CR", "Foto UT & PT, Tabel Plan, contoh hitung", "2"),
    ("22–28", "Studi Kasus Elbow Pulverizer PLTU", "Cast iron AISI 1026, 80°C, 300 Pa, 1,914 m/s; menipis 37,2→2,70 mm; 155–220 HV vs 59 HGI; grafit tipe V; CFD laju erosi 4,9548×10⁻¹¹ m³/s puncak di 20°; section replacement + UT + coating.", "—", "Foto elbow bocor, metalografi, kontur CFD, grafik sudut", "4"),
]

doc5 = [
    ("1 (S.1–2)", "Komponen Pipeline & Plant Piping", "Pig launcher, straight pipe, flange, block valve, bend/elbow, tee, pig receiver.", "—", "Diagram komponen pipeline & foto plant", "2"),
    ("2–3 (S.3–6)", "Standar Pipa, NPS/Schedule, Elbow vs Bend", "ASME B36.10M, B36.19M, API 5L, ASTM A106/A211/A376; Tabel E2.1; Short radius elbow (1D), Long radius (1,5D), Pipe bend (≥3D).", "Radius belokan: 1D, 1,5D, ≥3D", "Tabel E2.1 Pipa Komersial & foto elbow/bend", "2"),
    ("4–6 (S.7–12)", "Fittings & Klasifikasi Flange", "Miter bend (1–3 segmen), Tee, Coupling, Cap, Plug, Bushing, Cross, Concentric vs Eccentric Reducer; 10 tipe Flange (Weld Neck, Slip-On, Lap Joint, Blind, dll).", "—", "Gambar teknik fittings & 10 penampang flange", "2"),
    ("7–8 (S.13–16)", "Klasifikasi Valve & Maintenance Elements", "Rotary (Ball, Check, Plug, Butterfly), Sliding (Gate, Globe, Needle), Flexible (Diaphragm, Pinch); Routine vs Emergency maintenance.", "—", "Gambar 9 jenis valve", "2"),
    ("9–10 (S.17–20)", "Aktivitas Rutin, Non-Rutin & Kode", "12 aktivitas rutin; non-rutin (trenching, hot tapping, pigging, welding, safety management/PTW/confined space); EUB 2003 (ROW min. 1×/th).", "—", "Daftar aktivitas rutin & non-rutin", "2"),
    ("11–12 (S.21–24)", "Persiapan Kerja & Tabel 2-1 Jadwal Kode", "7 item persiapan; Jadwal kode (ROW tahunan, Patrol B31.8 Class 1–2: 1 th, Class 3: 6 bln, Class 4: 3 bln; CP ≤15 bln; Internal <6 bln; Valve tahunan; Relief <5 th).", "—", "Tabel 2-1 Routine Maintenance Schedule", "2"),
    ("13–15 (S.25–30)", "ROW, Proteksi Lingkungan & Markers", "ROW lebar 10–50 m, safety zone 30 m tiap sisi; 3 fokus ROW (vegetasi, erosi, landowner); 8 fokus pasca-konstruksi; 5 jenis signs/markers.", "ROW 10–50 m; Safety zone 30 m", "Penampang ROW & gambar rambu", "2"),
    ("16–18 (S.31–36)", "Surveillance, Site & Air Patrol", "11 kondisi tak aman ROW; site maintenance (pagar, jalan akses, depth of cover, ekskavasi); Air patrol bulanan & Tabel 2-2 (Geotechnical, Foreign activity, Leaks).", "—", "Foto stasiun & Tabel 2-2 Air Patrol", "2"),
    ("19–23 (S.37–46)", "Pipeline Pigging: Trap & Klasifikasi Pigs", "Tujuan pigging; komponen Launching & Receiving Trap; 3 kelas Pig: Utility (Cleaning/Sealing), ILI Tools (Smart MFL/TFI/UT & Caliper/Inertial), Gel Pigs (4 jenis).", "—", "Skema Trap, bagan jenis pig, foto pig", "3"),
    ("24–27 (S.47–54)", "Integrity Assessment, Defect & Repair", "7 mekanisme kegagalan; konsekuensi bisnis vs keselamatan; 10 jenis cacat; 11 teknik perbaikan & Tabel 2-3 (Grinding, Weld deposition, Sleeve, Hot tap, Cutout).", "—", "Tabel 2-3 Repair Applications & 4 foto", "3"),
    ("28–30 (S.55–60)", "Integrity Management Program (API 1160)", "U.S. DOT & API 1160 untuk High-Consequence Areas (HCAs); 7 prinsip API 1160; 7 elemen IM Program; 5 elemen Baseline Assessment Plan.", "—", "Daftar prinsip & elemen API 1160", "2"),
]

doc6 = [
    ("1–4", "Cover, Pengertian & 4 Fungsi Valve", "Fungsi umum membuka/menghambat/menutup; 4 fungsi industri: Isolating, Non-return (NRV), Control, Safety Relief (SRV).", "—", "Exploded view ball valve & gambar teknik", "2"),
    ("5", "Komponen Utama Valve", "Pressure-retaining (Body, Bonnet, Disc, Valve trim) vs Non-pressure-retaining (Seat, Stem, Packing, Stem protector, Back seat, Yoke).", "—", "Gambar Trunnion Ball Valve API 6D & BOM", "2"),
    ("6–9", "Klasifikasi & Prinsip Kerja 5 Valve", "Gate (linear, isolasi, ΔP rendah), Globe (linear, throttling, ΔP tinggi), Ball (rotari 90°, fast-acting), Butterfly (rotari 90°, pipa besar), Check (cegah backflow).", "Rotari: 0° (Open) – 90° (Closed)", "Penampang Gate, Globe, Ball, Butterfly, Check", "3"),
    ("10–12", "Operator vs Actuator, Fail-Safe & Skematik", "Manual (handwheel, lever, gear) vs Actuator (pneumatic, electric, hydraulic); Spring-return Fail-Open, Fail-Close, Fail-in-Place; skematik 6 blok.", "—", "Tabel perbandingan, Fail-Safe, diagram alir", "3"),
    ("13–17", "Failure Modes, Mechanisms, FMEA & Gejala", "6 Failure Modes (Internal/External leakage, Stuck, Seat/Stem damage, Actuator failure); 6 mekanisme; FMEA 6 komponen; 6 gejala & dampak.", "—", "Tabel Failure Modes, Mechanisms, FMEA, Gejala", "3"),
    ("18–20", "Metode Inspeksi, Monitoring & Decision Matrix", "4 metode (Visual, Functional, Leakage, Stroke test); 8 parameter monitoring (P, ΔP, flow, T, vibrasi, posisi, air supply, stroke time); Decision Matrix.", "—", "Tabel metode, 8 parameter, Decision Matrix", "3"),
    ("21–24", "Strategi, 5 Aktivitas & Maintenance Plan", "PM Plan; 5 strategi; 5 aktivitas (Lubrication, Packing, Seat lapping, Stem inspection, Overhaul); Standard Plan (3 bln, 6 bln, overhaul).", "—", "Tabel PM Plan, Strategi, Standard Plan", "3"),
    ("25–29", "Mini Case Study Internal Leakage & Standar", "Gate valve closed tapi fluida lolos (internal leakage); 6 penyebab & tindakan (bersihkan, lapping, ganti seat/disc, kalibrasi travel limit); 4 post-tests; API 598 & ISO 5208.", "—", "Skema Fail-Closed valve & tabel aksi", "3"),
]

doc7 = [
    ("1–4 (S.1–8)", "Umum AST & 4 Studi Insiden Nyata", "AST DP < 2,5 psig; persyaratan venting, CP, pad, overfill, label; 4 insiden: atap terbang (relief lambat), kolaps vakum (plastik tutup vent), LPG sphere ambruk (korosi kaki), hydrotest pecah (air dingin).", "DP AST < 2,5 psig", "4 foto insiden tangki & vessel", "3"),
    ("5–7 (S.9–14)", "Tank vs PV, 4 Kapasitas & Tipe Atap", "Tank (<15 psig, hidrostatis) vs PV; kapasitas Nominal, Geometry, Storage, Net Working (HLL-LLL); komponen AST; 6 tipe atap (Cone/Dome IFR, Self-supporting, Supported, Hanging).", "—", "Diagram kapasitas, gambar AST, 6 skema atap", "3"),
    ("8–9 (S.15–18)", "Codes & Standards & Aktivitas O&M", "API 650 (≤250°F, <2,5 psig), API 620 (<15 psig), API 653, RP 575/576/579, Spec 12D (500–10.000 bbl), Spec 12F (90–500 bbl); 10 aktivitas O&M.", "—", "Daftar kode standar & checklist O&M", "2"),
    ("10–13 (S.19–26)", "Transfer Procedure & Spill Prevention", "5 pertimbangan transfer; tahap sebelum, selama, selesai (endapkan 6–24 jam cek air); Tabel Oil Loss by Drips & Drops (1 tetes/10 dtk = 40 gal/th s.d. stream = 8.600 gal/th); 5 penyebab & 8 pencegahan.", "Konversi laju tetesan ke gal/tahun", "Tabel Oil Loss by Drips and Drops", "3"),
    ("14–19 (S.27–38)", "Basic Inspection, Cleaning & Typical Damages", "7 fokus Basic Inspection; Tank Cleaning & Facility Maintenance; 12 kerusakan tipikal AST (settlement, sinking, cavity, CUI, buckling, lap joint, air di floating roof).", "—", "12 foto dokumentasi kerusakan AST", "3"),
    ("20–25 (S.39–50)", "Evaluasi & Perbaikan API 653", "4 pilar API 653; 10 kriteria Suitability; evaluasi Roof, Shell (pitting, buckling angin/vakum, distorsi), Bottom (kebocoran, 10 penyebab, API 651/652, remaining 10 th, 4 mitigasi), Foundation.", "Evaluasi bottom: periode 10 tahun", "Bagan alur 4 tahap API 653", "3"),
    ("26–30 (S.51–59)", "Maintenance Management, EEMUA 159 & LCC", "Inspeksi eksternal tiap 5 th atau ¼ umur korosi shell; EEMUA 159; 4 fase; 7 langkah Out-of-service; Total Life-Cycle Cost & 3 Indirect Cost serta cara menekannya.", "T_eks = min(5 th; ¼ × RL_shell)", "Siklus 4 fase, 7 langkah EEMUA, grafik LCC", "3"),
]

doc8 = [
    ("1–4", "Prinsip Kerja, Perbandingan AST vs PV & Aplikasi", "Tabel 10 parameter AST (API 650/653, <2,5 psig, hidrostatis, breather) vs PV (ASME Sec VIII/API 510, >15 psig, internal stress, PSV); aplikasi 5 peralatan di 4 sektor industri.", "—", "Tabel 10 parameter & Tabel Aplikasi", "2"),
    ("5–10", "Komponen Utama & Jenis AST serta PV", "AST (Shell makin tebal ke bawah, wind girder, davit arm, bitumen sand); PV (Head ellipsoidal 2:1/torispherical/hemispherical, saddle/skirt/leg); 5 jenis AST & 5 jenis PV.", "—", "Diagram Fixed Cone Roof & PV Horizontal", "2"),
    ("11–12", "FMEA Atmospheric Tank & Pressure Vessel", "Failure Mode, Possible Cause, Failure Effect, dan Gejala Awal pada Shell, Bottom plate, Nozzle/flange, Roof, Las, Fondasi/support.", "—", "Dua tabel FMEA 5 kolom", "2"),
    ("13–18", "Inspeksi API 510, 7 NDT, CR/RL & Strategi", "5 jenis inspeksi API 510; 6 parameter; 7 alat NDT (VT, Thermography, RT, UT, ET, MT, PT); rumus CR & RL; Maintenance Plan (PSV ±3% API 576, gauge ±1%, MFL 10 th API 653).", "CR = (t_prev-t_act)/Δt; RL = (t_act-t_req)/CR", "Alur keputusan, tabel strategi & plan", "3"),
    ("19–23", "Studi Kasus PV Inlet Scrubber V-301", "SA-283 Gr.C, 150 psig, 200°F, OD=609,6 mm, E=1, S=15.700 psi; CML API 510 5.6.3; ASME Sec VIII Div.1 (t_min, K, MAWP); aturan CR<0 → 0,125 mm/th; t_min=2,904 mm, MAWP=462,66 psi, RL=52,61 th.", "t_min,shell = P·OR/(SE+0,4P); t_min,head = P·OD·K/(2SE+2P(K-0,1))", "Foto V-301, peta CML, tabel UT, flowchart, 3 grafik", "4"),
    ("24–33", "Studi Kasus AST Surge Tank T-101 & Lampiran", "Thermography deteksi endapan pasir 4 ft (101°F vs 127°F); PdM pengerukan; Proaktif redesain cone-down bottom & upgrade pompa API 610 S-5 ke S-6 (12% Cr); simbol ASME Sec VIII.", "—", "Citra thermography, foto pompa, tabel bottom & API 610", "3"),
]

doc9 = [
    ("1–3", "Urgensi, Definisi & 3 Prinsip Kerja CP", "3 alasan CP (ekonomi, keselamatan/keandalan, pencemaran); jadikan struktur katoda; 3 prinsip: arus DC, potensial ≤ -850 mV vs Cu/CuSO4, sinergi coating (coating holidays).", "E ≤ -850 mV vs Cu/CuSO4", "Skema sel elektrokimia CP & foto elektroda", "2"),
    ("4–5", "Jenis Sistem (SACP vs ICCP) & 3 Komponen", "SACP/anoda korban (Mg, Zn, Al; self-powered) vs ICCP (Transformer Rectifier + MMO, HSCI, Grafit); 3 komponen: Sumber Arus, Anoda, Struktur.", "—", "Diagram SACP vs ICCP & instalasi 3D", "2"),
    ("6–9", "Dasar Evaluasi, Aplikasi & Perbandingan", "Kesenjangan implementasi (distribusi arus, coating rusak, koneksi); 3 sektor (migas, maritim, tangki/beton); kelebihan & kekurangan SACP vs ICCP.", "—", "Bagan perbandingan SACP vs ICCP", "2"),
    ("10–11", "Integrasi CP pada PM & PdM", "PM (Preventive Design & Routine Inspection di Test Station); PdM (Continuous monitoring reference electrode & corrosion coupon; Depolarization Testing 100 mV: E_off-i vs E_off-24h).", "ΔE = |E_off-i - E_off-24h| ≥ 100 mV", "Diagram Test Station & foto multimeter", "2"),
    ("12–13", "Integrasi CP pada Proactive & Corrective", "Proaktif/RCA (mitigasi Stray Current rel kereta listrik & optimasi distribusi anoda sesuai resistivitas tanah); Korektif (ganti anoda terdeplesi, perbaiki kabel & rectifier).", "—", "Ilustrasi Stray Current, Anode & Rectifier Repair", "2"),
    ("14–17", "Kesimpulan, Variabel Operasi & Pembahasan", "Asset Lifecycle Management (PM+PdM+Proactive); variabel operasi (luas, coating, resistivitas, suhu, kelembapan); underprotection vs overprotection; zona risiko korosi.", "—", "Foto rectifier lapangan & bagan variabel", "2"),
]

all_docs = [doc1, doc2, doc3, doc4, doc5, doc6, doc7, doc8, doc9]
total_q = sum(int(r[5]) for d in all_docs for r in d)
assert total_q == 200, f"Expected 200, got {total_q}"

html_part1 = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="eas_style.css">
<title>Bank Soal &amp; Pembahasan EAS — Teknik dan Manajemen Perawatan</title>
</head>
<body>

<div class="cover">
    <div class="cover-badge">EVALUASI AKHIR SEMESTER (EAS) — TEKNIK DAN MANAJEMEN PERAWATAN</div>
    <h1>MODUL MASTER BANK SOAL, PEMBAHASAN &amp; PAKET UJIAN</h1>
    <h2>Model Ujian Bagian A (Jawaban Singkat, Numerik, Analisis &amp; Studi Kasus)</h2>
    <div class="cover-box">
        <h3>Cakupan Komprehensif 9 Dokumen Materi (253 Halaman)</h3>
        <ul>
            <li><strong>Dokumen 1:</strong> <em>Unbalance Mass</em> (15 Halaman) — Definisi, Gaya Sentrifugal, Jenis, Klasifikasi, Rasio L/D, ISO Balance Grade.</li>
            <li><strong>Dokumen 2:</strong> <em>Tribologi</em> (27 Halaman) — Gesekan, Keausan, Pelumasan, Kurva Stribeck, FMEA, Monitoring, 5R, Kasus Overheating Bearing.</li>
            <li><strong>Dokumen 3:</strong> <em>Lubrication Management</em> (44 Halaman) — ICML 55.1, ISO 3448, NLGI/ASTM D217, ISO 4406, ASTM D6224, Kurva P-F, TPM/CIL, KPI/OEE, Kasus Bearing 7210.</li>
            <li><strong>Dokumen 4:</strong> <em>Piping &amp; Pipeline — Kelompok 2</em> (28 Halaman) — ASME B31, Parameter Operasi, NDE/ILI, FFS, RCM, Hitung CR/RL, Kasus Elbow Pulverizer PLTU.</li>
            <li><strong>Dokumen 5:</strong> <em>Piping and Pipeline Maintenance</em> (30 Halaman / 60 Slide) — NPS/Schedule, Fittings, Flange, Valve, Jadwal Kode, ROW, Air Patrol, Pigging, Repair, API 1160.</li>
            <li><strong>Dokumen 6:</strong> <em>Valve and Valve Operator/Actuator</em> (29 Halaman) — 4 Fungsi Industri, Komponen, 5 Jenis Valve, Operator vs Actuator, Fail-Safe, FMEA, Kasus Internal Leakage.</li>
            <li><strong>Dokumen 7:</strong> <em>Tank and Pressure Vessel Maintenance</em> (30 Halaman / 59 Slide) — Insiden Nyata, Kapasitas, API 650/620/653, Transfer &amp; Spill Prevention, EEMUA 159, Life-Cycle Cost.</li>
            <li><strong>Dokumen 8:</strong> <em>Atmospheric Tank &amp; Pressure Vessels</em> (33 Halaman) — AST vs PV, API 510, 7 NDT, ASME Sec VIII Div.1, Kasus Scrubber V-301 &amp; Surge Tank T-101.</li>
            <li><strong>Dokumen 9:</strong> <em>Cathodic Protection</em> (17 Halaman) — Prinsip Elektrokimia, SACP vs ICCP, PM/PdM (Depolarisasi 100 mV), Proaktif (Stray Current), Korektif.</li>
        </ul>
    </div>
    <div class="cover-box">
        <h3>Struktur Dokumen (5 Tahap Terverifikasi)</h3>
        <ul>
            <li><strong>TAHAP 1 — Peta Cakupan Materi:</strong> Pemetaan halaman demi halaman seluruh 9 dokumen (konsep, rumus, tabel/grafik, distribusi soal).</li>
            <li><strong>TAHAP 2 — Soal Latihan Utama (Paket A — 200 Soal):</strong> Format Jawaban Singkat identik dengan contoh lembar ujian (30% Mudah, 40% Sedang, 30% Sulit).</li>
            <li><strong>TAHAP 3 — Kunci Jawaban &amp; Pembahasan Lengkap (200 Soal):</strong> Jawaban akhir, konsep, rumus, substitusi angka, langkah perhitungan, satuan, diagnosis, dan referensi halaman.</li>
            <li><strong>TAHAP 4 — Tabel Pemeriksaan Cakupan:</strong> Audit kelengkapan 100% seluruh 253 halaman materi berstatus <em>Sudah diujikan</em>.</li>
            <li><strong>TAHAP 5 — Paket Ujian Tambahan (80 Soal + Kunci Lengkap):</strong> Paket B (Paralel, 25 soal), Paket C (Prediksi EAS, 20 soal), Paket Remedial (15 soal), dan Paket Pengayaan (20 soal).</li>
        </ul>
    </div>
    <div class="cover-meta">
        Disusun sebagai Referensi Persiapan Evaluasi Akhir Semester (EAS)<br>
        Total Koleksi: <strong>280 Soal Unik &amp; Pembahasan Mendalam</strong> | Departemen Teknik Mesin — FT-IRS
    </div>
</div>

<h1 class="stage-title">TAHAP 1 — PETA CAKUPAN MATERI (253 HALAMAN / 9 DOKUMEN)</h1>
<div class="instruction-box">
    <strong>Analisis Struktur Materi:</strong> Seluruh 9 dokumen telah dianalisis secara berurutan dari halaman pertama hingga terakhir. Distribusi tingkat kesulitan pada <strong>200 Soal Paket Utama (Paket A)</strong> dirancang proporsional: <strong>60 soal Mudah (30%)</strong> mencakup definisi, istilah, fungsi, dan identifikasi; <strong>80 soal Sedang (40%)</strong> mencakup penerapan konsep, konversi satuan, interpretasi tabel/grafik, dan perhitungan langsung; serta <strong>60 soal Sulit (30%)</strong> mencakup analisis sebab-akibat, perhitungan bertahap, diagnosis kerusakan, dan studi kasus rekayasa. Seluruh 80 soal tambahan pada Tahap 5 melengkapi pendalaman per paket tanpa mengulang butir soal utama.
</div>

<h2 class="doc-title">Dokumen 1: 1.Unbalance Mass-1.pdf (15 Halaman — 20 Soal Utama: No. 1–20)</h2>
{make_map_table(doc1)}

<h2 class="doc-title">Dokumen 2: 2.Tribologi_Teknik_Manajemen_Perawatan.pptx.pdf (27 Halaman — 28 Soal Utama: No. 21–48)</h2>
{make_map_table(doc2)}

<h2 class="doc-title">Dokumen 3: 3.Lubrication Management - Kelompok 5.pdf (44 Halaman — 36 Soal Utama: No. 49–84)</h2>
{make_map_table(doc3)}

<h2 class="doc-title">Dokumen 4: 4.1.Piping &amp; Pipeline - Kelompok 2.pdf (28 Halaman — 22 Soal Utama: No. 85–106)</h2>
{make_map_table(doc4)}

<h2 class="doc-title">Dokumen 5: 4.Piping and Pipeline Maintenance.pdf (30 Halaman / 60 Slide — 24 Soal Utama: No. 107–130)</h2>
{make_map_table(doc5)}

<h2 class="doc-title">Dokumen 6: 5.Valve and Valve OperatorActuator - Kelompok 9.pdf (29 Halaman — 22 Soal Utama: No. 131–152)</h2>
{make_map_table(doc6)}

<h2 class="doc-title">Dokumen 7: 6.1.Tank and Pressure Vessel Maintenance.pdf (30 Halaman / 59 Slide — 20 Soal Utama: No. 153–172)</h2>
{make_map_table(doc7)}

<h2 class="doc-title">Dokumen 8: 6.TANK &amp; PRESSURE VESSELS.pdf (33 Halaman — 16 Soal Utama: No. 173–188)</h2>
{make_map_table(doc8)}

<h2 class="doc-title">Dokumen 9: 7.cathodic protection - kelompok 3.pdf (17 Halaman — 12 Soal Utama: No. 189–200)</h2>
{make_map_table(doc9)}

</body>
</html>
"""

with open("eas_tmp_part_01.html", "w", encoding="utf-8") as f:
    f.write(html_part1)

html_to_pdf("eas_tmp_part_01.html", "eas_tmp_part_01.pdf")
r1 = PdfReader("eas_tmp_part_01.pdf")
print(f"Part 1 generated successfully: {len(r1.pages)} pages, total mapped questions = {total_q}")

