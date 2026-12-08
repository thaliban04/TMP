import math
from pypdf import PdfReader
from render_pdf import html_to_pdf

# === VERIFY ALL NUMERIC CALCULATIONS IN PART 5 ===
# B1: m=12g=0.012kg, r=100mm=0.1m, n=3000 rpm -> omega=314.1593 -> F = 0.012*0.1*omega^2 = 118.44 N
assert round(0.012 * 0.1 * (2 * math.pi * 3000 / 60) ** 2, 2) == 118.44
# B2: L=900mm, D=350mm -> L/D = 2.57 > 2 -> Two-plane
assert round(900 / 350, 2) == 2.57
# B4: mu = 150 / 600 = 0.25 -> let's use F_n=1200 N, F_r=180 N -> mu = 0.15
assert 180 / 1200 == 0.15
# B5: SKF rule: 70C -> 115C (deltaT = 45C = 3 * 15C), initial 4000 h -> 4000 * 0.5^3 = 500 h
assert 4000 * (0.5 ** 3) == 500.0
# B7: ISO VG 68 +/- 10% -> 61.2 to 74.8 cSt
assert (round(68 * 0.9, 1), round(68 * 1.1, 1)) == (61.2, 74.8)
# B8: ISO 4406: target 17/15/12, actual 19/17/14 -> +2 kode -> 2^2 = 4x lipat -> Alarm
assert 2 ** (19 - 17) == 4
# B9: P-F = 60 hari -> normal <= 30 hari; alarm = 15 s.d. 20 hari
assert (60 / 2, 60 / 4, 60 / 3) == (30.0, 15.0, 20.0)
# B11: CR = (10.0 - 9.1)/3 = 0.30 mm/th; t_req = 6.1 mm -> RL = (9.1 - 6.1)/0.30 = 10.0 th
assert round((10.0 - 9.1) / 3, 2) == 0.30
assert round((9.1 - 6.1) / 0.30, 1) == 10.0
# B13: D = 16 inch = 406.4 mm -> Long radius 1.5D = 609.6 mm; Pipe bend 5D = 2032 mm
assert (round(1.5 * 406.4, 1), round(5 * 406.4, 1)) == (609.6, 2032.0)
# B20: RL_shell = 24 tahun -> 1/4 * 24 = 6 tahun -> min(5, 6) = 5 tahun
assert min(5, 24 / 4) == 5
# B22: ASME Sec VIII shell: P=150 psig, OR=304.8 mm, S=15700 psi, E=1.0 -> t_min = 150*304.8/(15700+60) = 2.901 mm
t_b22 = (150 * 304.8) / (15700 * 1.0 + 0.4 * 150)
assert round(t_b22, 3) == 2.901
# B25: Depolarisasi: E_off-i = -780 mV, E_off-24h = -705 mV -> deltaE = 75 mV < 100 mV -> BELUM terproteksi memadai
assert abs(-780 - (-705)) == 75

# C1: ISO G 2.5 at n=1500 rpm -> omega = 157.08 rad/s -> e_per = 2500 / 157.0796 = 15.92 g.mm/kg
assert round(2500 / (2 * math.pi * 1500 / 60), 2) == 15.92
# C5: OEE: scheduled 500 h, 5 breakdowns, total downtime 25 h -> uptime=475 h, A=95%, MTBF=95 h, MTTR=5 h; P=90%, Q=96% -> OEE = 82.08%
assert round((475 / 500) * 0.90 * 0.96 * 100, 2) == 82.08
# C8: Hydrotest DP = 32 bar -> 1.25x = 40 bar; 1.5x = 48 bar
assert (1.25 * 32, 1.5 * 32) == (40.0, 48.0)
# C15: Oil loss 1 tetes/10 detik = 40 gal/th -> 5 titik x $4/gal = 200 gal/th -> $800/th
assert 5 * 40 * 4 == 800
# C17: API 510 RL: t_act=8.0 mm, t_min=3.5 mm, CR=0.25 mm/th -> RL = 18 th -> next insp = min(9, 10) = 9 th
assert min(0.5 * ((8.0 - 3.5) / 0.25), 10) == 9.0

# P1: M=40 kg, G=6.3, n=1800 rpm -> omega=188.50 -> e_per = 6300/188.4956 = 33.42 g.mm/kg -> U_per = 40 * 33.4225 = 1336.9 g.mm -> at r=200 mm, m_max = 6.68 g
eper_p1 = 6300 / (2 * math.pi * 1800 / 60)
uper_p1 = 40 * eper_p1
m_p1 = uper_p1 / 200
assert round(m_p1, 2) == 6.68
# P5: Bearing ball n=1200 rpm, C=45000 N, P=3000 N -> C/P=15 -> Lh = (1e6/72000)*3375 = 46875 jam = 1953.13 hari
lh_p5 = (1e6 / (60 * 1200)) * (45000 / 3000) ** 3
assert round(lh_p5, 2) == 46875.0
# P16: Ellipsoidal head D/2h = 1.8 -> K = (1/6)(2 + 3.24) = 0.8733; P=250 psi, OD=1000 mm, S=17500 psi, E=0.85 -> t_min = 250*1000*0.87333 / (2*17500*0.85 + 2*250*(0.87333-0.1)) = 218333.33 / (29750 + 386.67) = 7.24 mm
k_p16 = (1 / 6) * (2 + 1.8 ** 2)
t_p16 = (250 * 1000 * k_p16) / (2 * 17500 * 0.85 + 2 * 250 * (k_p16 - 0.1))
assert round(t_p16, 2) == 7.24

# === TAHAP 4: AUDIT CAKUPAN 100% ===
coverage_audit = [
    ("Dok 1", "1.Unbalance Mass-1.pdf", "15", "Hal. 1–15", "No. 1–20 (20 soal)", "B1–B2, C1–C2, R1–R2, P1–P2 (8 soal)", "28"),
    ("Dok 2", "2.Tribologi_Teknik_Manajemen_Perawatan.pptx.pdf", "27", "Hal. 1–27", "No. 21–48 (28 soal)", "B3–B5, C3–C4, R3–R4, P3–P4 (9 soal)", "37"),
    ("Dok 3", "3.Lubrication Management - Kelompok 5.pdf", "44", "Hal. 1–44", "No. 49–84 (36 soal)", "B6–B9, C5–C7, R5–R6, P5–P7 (12 soal)", "48"),
    ("Dok 4", "4.1.Piping & Pipeline - Kelompok 2.pdf", "28", "Hal. 1–28", "No. 85–106 (22 soal)", "B10–B12, C8–C9, R7–R8, P8–P9 (9 soal)", "31"),
    ("Dok 5", "4.Piping and Pipeline Maintenance.pdf", "30 (60 slide)", "Hal. 1–30", "No. 107–130 (24 soal)", "B13–B15, C10–C11, R9–R10, P10–P11 (9 soal)", "33"),
    ("Dok 6", "5.Valve and Valve OperatorActuator - Kelompok 9.pdf", "29", "Hal. 1–29", "No. 131–152 (22 soal)", "B16–B18, C12–C13, R11, P12–P14 (9 soal)", "31"),
    ("Dok 7", "6.1.Tank and Pressure Vessel Maintenance.pdf", "30 (59 slide)", "Hal. 1–30", "No. 153–172 (20 soal)", "B19–B20, C14–C15, R12, P15 (6 soal)", "26"),
    ("Dok 8", "6.TANK & PRESSURE VESSELS.pdf", "33", "Hal. 1–33", "No. 173–188 (16 soal)", "B21–B22, C16–C18, R13–R14, P16–P18 (10 soal)", "26"),
    ("Dok 9", "7.cathodic protection - kelompok 3.pdf", "17", "Hal. 1–17", "No. 189–200 (12 soal)", "B23–B25, C19–C20, R15, P19–P20 (8 soal)", "20"),
]

audit_rows_html = []
for row in coverage_audit:
    audit_rows_html.append(
        f"<tr>"
        f"<td style='text-align:center;'><strong>{row[0]}</strong></td>"
        f"<td>{row[1]}</td>"
        f"<td style='text-align:center;'>{row[2]}</td>"
        f"<td style='text-align:center;'>{row[3]}</td>"
        f"<td>{row[4]}</td>"
        f"<td>{row[5]}</td>"
        f"<td style='text-align:center;'><strong>{row[6]}</strong></td>"
        f"<td style='text-align:center;'><span class='status-ok'>Sudah diujikan (100%)</span></td>"
        f"</tr>"
    )

# === TAHAP 5: 4 PAKET TAMBAHAN (80 SOAL UNIK) ===
# Format tuple: (code, question, src, answer, explanation, calc_or_diag)

paket_b = [
    ("B1", "Sebuah rotor blower memiliki massa tak seimbang m = 12 gram pada radius r = 100 mm dan berputar pada 3.000 rpm. Hitung gaya sentrifugal (F) dalam satuan Newton.", "Dok 1, Hal. 4",
     "F = 118,44 N", "Konversi m = 0,012 kg, r = 0,10 m, dan ω = 2π(3.000)/60 = 314,16 rad/s untuk mendapatkan gaya sentrifugal radial.",
     "F = m·r·ω² = 0,012 × 0,10 × (314,16)² = 0,0012 × 98.696,04 = 118,44 N."),
    ("B2", "Sebuah silinder pemanas (roller) berdiameter D = 350 mm dan panjang L = 900 mm akan diseimbangkan. Hitung rasio L/D dan tentukan jumlah bidang penyeimbangan wajibnya.", "Dok 1, Hal. 14",
     "L/D = 2,57 → Two-Plane Balancing (dua bidang)", "Karena L/D > 2, komponen ketakseimbangan kopel sangat signifikan sehingga rotor wajib diseimbangkan secara dinamik pada dua bidang koreksi.",
     "L/D = 900 / 350 = 2,57 (> 2)."),
    ("B3", "Mekanisme keausan yang disebabkan oleh partikel keras asing yang terperangkap di antara dua permukaan bergerak dan meninggalkan alur goresan (groove/scratch) disebut __________ wear.", "Dok 2, Hal. 8 (Page 08)",
     "Abrasive wear (keausan abrasif)", "Partikel keras (debu silika, serpihan logam) bertindak seperti pahat mikro yang menyayat permukaan lunak menghasilkan pola groove/scratch.", "—"),
    ("B4", "Sebuah komponen peluncur menerima beban normal F_n = 1.200 N dan memerlukan gaya dorong konstan F_r = 180 N agar meluncur mulus. Hitung koefisien gesek kinetiknya.", "Dok 2, Hal. 6 (Page 06b)",
     "μ_k = 0,15", "Hukum gesekan kering mendefinisikan koefisien gesek sebagai rasio gaya gesek tangensial terhadap gaya normal.",
     "μ_k = F_r / F_n = 180 / 1.200 = 0,15."),
    ("B5", "Berdasarkan aturan SKF (setiap kenaikan 15°C di atas 70°C interval grease dipotong setengah), sebuah bearing dengan interval standar 4.000 jam pada 70°C kini bekerja pada suhu 115°C. Hitung interval relubrikasi barunya.", "Dok 2, Hal. 23 (Page 23)",
     "500 jam", "Kenaikan 45°C di atas 70°C setara 3 kali kelipatan 15°C sehingga interval menjadi (½)³ = 1/8 dari kondisi standar.",
     "ΔT = 115 - 70 = 45°C → n = 45/15 = 3 → Interval = 4.000 × (0,5)³ = 500 jam."),
    ("B6", "Pada uji kekerasan grease ASTM D217, mengapa grease kelas NLGI 2 (penetrasi 265–295) menjadi standar paling populer di industri umum?", "Dok 3, Hal. 17",
     "Karena memiliki keseimbangan optimal antara kemampuan menahan diri di dalam housing (tidak mudah meleleh/bocor) dan kemudahan dipompa/melepas oli ke kontak bearing", "NLGI 2 cukup kaku untuk retensi pada bearing standar namun masih mudah mengalir saat diberikan dengan grease gun.", "—"),
    ("B7", "Hitung batas minimum dan maksimum viskositas kinematik pada 40°C (dalam cSt) yang diizinkan oleh standar ISO 3448 untuk oli hidrolik kelas ISO VG 68.", "Dok 3, Hal. 16",
     "Minimum = 61,2 cSt; Maksimum = 74,8 cSt", "Standar ISO 3448 menetapkan toleransi ±10% dari nilai tengah kelas viskositas pada suhu 40°C.",
     "Min = 68 × 0,90 = 61,2 cSt; Maks = 68 × 1,10 = 74,8 cSt."),
    ("B8", "Target kebersihan oli gearbox ditetapkan pada kode ISO 4406 sebesar 17/15/12, namun hasil lab menunjukkan 19/17/14. Berapa kali lipat kenaikan jumlah partikelnya dan apa status kondisinya?", "Dok 3, Hal. 20",
     "Naik 4 kali lipat (2²); berstatus ALARM", "Setiap kenaikan 1 angka kode menggandakan jumlah partikel; kenaikan +2 kode di atas target masuk kategori Alarm yang memerlukan investigasi sumber kontaminasi dan filtrasi.",
     "Δkode = +2 → kelipatan = 2² = 4× lipat."),
    ("B9", "Sebuah bearing kompresor memiliki interval P-F terukur selama 60 hari. Tentukan interval inspeksi maksimum pada kondisi operasi normal dan saat alarm dini muncul.", "Dok 3, Hal. 22 (Slide 23)",
     "Normal: ≤ 30 hari; Saat alarm: 15 hingga 20 hari", "Interval inspeksi normal maksimum adalah ½ P-F, sedangkan saat alarm diperpendek menjadi ⅓ hingga ¼ P-F.",
     "Normal = 60 / 2 = 30 hari; Alarm = 60/4 s.d. 60/3 = 15–20 hari."),
    ("B10", "Sebutkan dua perbedaan utama antara metode uji tekanan Hydrostatic Testing dan Pneumatic Testing pada sistem perpipaan ditinjau dari media uji dan tingkat bahaya keselamatan.", "Dok 4, Hal. 15",
     "Hydrostatic memakai air (inkompresibel, energi tersimpan rendah, jauh lebih aman), sedangkan Pneumatic memakai udara/gas (kompresibel, energi ekspansi sangat tinggi, berisiko ledakan/pecahan fatal jika gagal)", "Pneumatic test hanya dilakukan jika air dilarang karena proses atau beban struktur tidak mampu menahan berat air.", "—"),
    ("B11", "Pengukuran UT pada CML sebuah pipa kimia menunjukkan ketebalan 10,0 mm (2023) dan 9,1 mm (2026). Jika t_required = 6,1 mm, hitung Corrosion Rate (mm/th) dan Remaining Life (tahun).", "Dok 4, Hal. 21",
     "CR = 0,30 mm/tahun; Remaining Life = 10,0 tahun", "Laju korosi dihitung dari selisih tebal dibagi selang waktu 3 tahun, lalu sisa margin tebal dibagi CR.",
     "CR = (10,0 - 9,1) / 3 = 0,30 mm/th; RL = (9,1 - 6,1) / 0,30 = 10,0 tahun."),
    ("B12", "Jelaskan peran metode Risk-Based Inspection (RBI) dalam siklus PDCA Integrity Management perpipaan.", "Dok 4, Hal. 17",
     "RBI memprioritaskan frekuensi dan metode inspeksi berdasarkan kombinasi probabilitas kegagalan (PoF) dan konsekuensi kegagalan (CoF) sehingga sumber daya inspeksi terfokus pada segmen berisiko tinggi", "Menggantikan inspeksi seragam berbasis waktu semata dengan alokasi risiko yang optimal.", "—"),
    ("B13", "Sebuah jalur pipa berdiameter D = 16 inci (406,4 mm) menggunakan Long Radius Elbow (1,5D) di area plant dan Pipe Bend 5D di jalur transmisi. Hitung jari-jari lengkungan keduanya dalam mm.", "Dok 5, Hal. 3 (Slide 6)",
     "Long Radius Elbow (1,5D) = 609,6 mm; Pipe Bend (5D) = 2.032,0 mm", "Radius lengkungan 5D pada transmisi memudahkan lintasan Smart Pig dan meminimalkan kehilangan tekanan.",
     "1,5 × 406,4 = 609,6 mm; 5 × 406,4 = 2.032,0 mm."),
    ("B14", "Mengacu pada Tabel 2-1 (Routine Maintenance Schedule), sebutkan interval patroli pipeline gas ASME B31.8 untuk Class 1–2 dan Class 3, serta interval pemeriksaan pipa terekspos (exposed pipe).", "Dok 5, Hal. 11–12 (Slide 22–24)",
     "Class 1–2: minimal 1×/tahun (12 bulan); Class 3: setiap 6 bulan (2×/tahun); Exposed pipe: minimal setiap 3 tahun", "Frekuensi patroli meningkat seiring kenaikan kepadatan populasi kelas lokasi.", "—"),
    ("B15", "Jelaskan perbedaan tujuan antara In-Line Inspection (ILI) menggunakan MFL (Magnetic Flux Leakage) dibanding Ultrasonic Testing (UT) pig pada pipeline.", "Dok 5, Hal. 22 (Slide 43–44)",
     "MFL mendeteksi kehilangan logam via distorsi medan magnet (cocok untuk gas maupun cairan tanpa couplant cair), sedangkan UT mengukur ketebalan dinding langsung via gelombang ultrasonik dengan akurasi sangat tinggi namun membutuhkan media cair (couplant)", "MFL unggul untuk pipa gas kering; UT unggul untuk pipa cairan dengan presisi pengukuran metal loss dan retak.", "—"),
    ("B16", "Pada sistem katup otomatis, sebutkan fungsi Positioner pada Pneumatic Control Valve.", "Dok 6, Hal. 10 & 12",
     "Membandingkan sinyal kontrol (misal 4–20 mA) terhadap posisi aktual stem katup lalu mengatur suplai tekanan udara ke aktuator agar bukaan katup presisi dan melawan gesekan packing", "Positioner mempercepat respons katup dan menghilangkan hysteresis.", "—"),
    ("B17", "Jika sebuah katup pengisolasi (Gate Valve) macet total (Valve Stuck) saat akan ditutup, sebutkan dua mekanisme penyebab utamanya dan dua langkah mitigasi PM.", "Dok 6, Hal. 14–16 & 21",
     "Penyebab: korosi/penumpukan kerak pada stem/seat dan pelumasan stem buruk (atau packing terlalu kencang). Mitigasi PM: pelumasan ulir stem berkala (3 bulan) dan partial/full stroke exercising rutin", "Katup yang jarang digerakkan sangat rentan mengalami seizure pada stem dan guide.", "—"),
    ("B18", "Tentukan mode Fail-Safe (Fail-Open, Fail-Close, atau Fail-in-Place) untuk katup kontrol aliran bahan baku yang jika berubah mendadak akan memicu gangguan fatal tetapi proses masih aman bila posisi dipertahankan sementara.", "Dok 6, Hal. 11",
     "Fail-in-Place (Fail-Last / Lock-Up)", "Menggunakan lock-up valve atau aktuator elektrik/hidrolik pengunci agar bukaan bertahan di posisi terakhir sampai operator mengambil alih.", "—"),
    ("B19", "Mengapa tangki penyimpanan cairan mudah terbakar harus dilengkapi sistem Overfill Protection (seperti High-High Level Alarm & shutdown) dan Secondary Containment (bund/dike)?", "Dok 7, Hal. 1–2 & 12–13",
     "Overfill Protection mencegah cairan meluap saat pengisian, sedangkan Secondary Containment menampung tumpahan jika terjadi kebocoran tangki/pipa agar tidak mencemari tanah, perairan, atau menyulut kebakaran luas", "Keduanya merupakan lapis perlindungan (layers of protection) utama terhadap spill.", "—"),
    ("B20", "Menurut API 653, jika sisa umur korosi dinding shell sebuah AST adalah 24 tahun, berapakah interval maksimum inspeksi visual eksternal formal yang diizinkan?", "Dok 7, Hal. 26 (Slide 51–52)",
     "5 tahun", "Aturan API 653 menetapkan nilai terkecil antara 5 tahun atau ¼ RL_shell.",
     "¼ × 24 = 6 tahun; min(5 tahun; 6 tahun) = 5 tahun."),
    ("B21", "Sebutkan tiga jenis Pressure Vessel berdasarkan orientasi/bentuk fisiknya dan satu contoh aplikasi masing-masing.", "Dok 8, Hal. 9–10",
     "(1) Horizontal PV (separator 3-fasa/storage bullet), (2) Vertical PV (inlet scrubber/kolom distilasi), (3) Spherical PV (tangki bola LPG bertekanan tinggi)", "Bentuk bola memiliki rasio luas permukaan terhadap volume paling efisien untuk tekanan tinggi.", "—"),
    ("B22", "Hitung ketebalan minimum dinding silinder Pressure Vessel (ASME Sec. VIII Div. 1) untuk P = 150 psig, jari-jari luar OR = 304,8 mm, S = 15.700 psi, dan efisiensi las E = 1,0.", "Dok 8, Hal. 21",
     "t_min,shell = 2,901 mm", "Menggunakan rumus desain silinder tekanan internal berbasis OR.",
     "t_min = (150 × 304,8) / (15.700 × 1,0 + 0,4 × 150) = 45.720 / 15.760 = 2,901 mm."),
    ("B23", "Mengapa logam Magnesium (Mg), Seng (Zn), dan Aluminium (Al) dapat digunakan sebagai anoda korban (SACP) untuk melindungi baja karbon?", "Dok 9, Hal. 4",
     "Karena ketiganya memiliki potensial elektroda lebih negatif (lebih aktif/anodik dalam deret galvanik) dibanding baja sehingga secara spontan teroksidasi dan mengalirkan elektron ke baja", "Prinsip sel galvanik membuat anoda korban habis perlahan sementara struktur baja tetap utuh.", "—"),
    ("B24", "Apa fungsi utama Test Station (kotak uji) yang dipasang di sepanjang jalur pipa bawah tanah berproteksi katodik?", "Dok 9, Hal. 10",
     "Menyediakan titik akses kabel yang aman dan terstandar untuk mengukur potensial pipe-to-soil terhadap elektroda referensi (Cu/CuSO₄), memeriksa kontinuitas kabel, dan menguji arus proteksi tanpa menggali tanah", "—", "—"),
    ("B25", "Hasil uji depolarisasi 100 mV pada sebuah pipa menunjukkan E_off-i = -780 mV dan E_off-24h = -705 mV (vs Cu/CuSO₄). Hitung ΔE dan simpulkan status proteksinya.", "Dok 9, Hal. 11",
     "ΔE = 75 mV → BELUM terproteksi memadai (underprotection)", "Baik kriteria -850 mV maupun kriteria depolarisasi ≥ 100 mV belum terpenuhi sehingga arus rectifier/anoda perlu ditingkatkan.",
     "ΔE = |-780 - (-705)| = 75 mV (< 100 mV)."),
]

paket_c = [
    ("C1", "Sebuah rotor turbin uap kelas ISO G 2,5 beroperasi pada n = 1.500 rpm. Hitung batas permissible residual specific unbalance (e_per) dalam g·mm/kg.", "Dok 1, Hal. 15",
     "e_per = 15,92 g·mm/kg", "Menghubungkan kelas kualitas keseimbangan ISO G dengan kecepatan sudut operasi.",
     "ω = 2π(1.500)/60 = 157,08 rad/s; e_per = (1.000 × 2,5) / 157,08 = 15,92 g·mm/kg."),
    ("C2", "Mengapa ketakseimbangan dinamik tidak dapat diperbaiki tuntas hanya dengan single-plane balancing?", "Dok 1, Hal. 5 & 13–14",
     "Karena ketakseimbangan dinamik mengandung komponen kopel (momen goyang antar dua bidang berbeda) yang memerlukan minimal dua massa koreksi pada dua bidang aksial terpisah untuk menyeimbangkan gaya sekaligus momennya", "—", "—"),
    ("C3", "Bandingkan gejala mikroskopik dan penyebab utama antara Corrosive Wear dan Erosive Wear pada komponen permesinan.", "Dok 2, Hal. 8 (Page 08)",
     "Corrosive wear: reaksi kimia/elektrokimia membentuk lapisan oksida rapuh yang mudah terkelupas oleh gesekan. Erosive wear: tumbukan partikel padat/tetesan fluida berkecepatan tinggi yang membentuk kawah/lubang (pit/crater) lokal", "—", "—"),
    ("C4", "Mengapa pengambilan sampel oli (oil sampling) tidak boleh dilakukan dari bagian paling dasar tangki (drain plug) yang diam tanpa flushing?", "Dok 2, Hal. 20 (Page 20)",
     "Karena dasar tangki mengakumulasi sedimen statis dan air endapan yang tidak representatif terhadap kondisi oli bersirkulasi aktif di zona kontak mesin", "Prinsip sampling representatif mewajibkan titik ambil di jalur sirkulasi aktif (live zone) sebelum filter.", "—"),
    ("C5", "Suatu lini mesin dijadwalkan bekerja 500 jam, mengalami 5 kali breakdown dengan total waktu perbaikan 25 jam. Jika Performance = 90% dan Quality = 96%, hitung Availability, MTBF, MTTR, dan OEE.", "Dok 3, Hal. 31–32",
     "A = 95,0%; MTBF = 95 jam; MTTR = 5 jam; OEE = 82,08%", "Mengukur efektivitas menyeluruh peralatan dari ketersediaan, kinerja kecepatan, dan kualitas produk.",
     "Uptime = 500 - 25 = 475 jam; A = 475/500 = 95%; MTBF = 475/5 = 95 jam; MTTR = 25/5 = 5 jam; OEE = 0,95 × 0,90 × 0,96 = 82,08%."),
    ("C6", "Sebutkan enam kategori kerugian utama (Six Big Losses) yang mengurangi nilai OEE pada sistem produksi.", "Dok 3, Hal. 32 (Slide 33)",
     "(1) Equipment failure/breakdown, (2) Setup & adjustment (keduanya menurunkan Availability); (3) Idling & minor stops, (4) Reduced speed (menurunkan Performance); (5) Process defects, (6) Startup/reduced yield (menurunkan Quality)", "—", "—"),
    ("C7", "Berdasarkan metode Taguchi (Celik dkk.) pada manajemen relubrikasi bearing, faktor apakah yang paling dominan menentukan umur bearing (Δ = 0,257) dibanding jumlah grease dan kecepatan putar?", "Dok 3, Hal. 19",
     "Interval relubrikasi (selang waktu pemberian grease)", "Ketepatan waktu penambahan grease jauh lebih menentukan dibanding sekadar menambah volume grease berlebih.", "—"),
    ("C8", "Sebuah jalur pipa transmisi memiliki tekanan desain DP = 32 bar. Hitung rentang tekanan uji hidrostatis (1,25× hingga 1,5× DP) dalam satuan bar.", "Dok 4, Hal. 15",
     "40 bar hingga 48 bar", "Memastikan integritas tekanan melampaui batas operasi desain dengan margin aman standar.",
     "Min = 1,25 × 32 = 40 bar; Maks = 1,5 × 32 = 48 bar."),
    ("C9", "Jelaskan tiga gejala abnormal yang terpantau saat operasi pipa yang mengindikasikan kemungkinan terjadinya korosi internal, kebocoran, atau penyumbatan.", "Dok 4, Hal. 16",
     "(1) Penurunan tekanan/aliran tak wajar atau kenaikan ΔP drastis, (2) Getaran/suara aliran abnormal (erosi/kavitasi), (3) Bercak basah/bau fluida/perubahan warna insulasi atau anomali termal pada dinding pipa", "—", "—"),
    ("C10", "Sebutkan perbedaan fungsi antara Welding Neck Flange, Slip-On Flange, dan Ring-Type Joint (RTJ) Flange.", "Dok 5, Hal. 5–6 (Slide 10–12)",
     "Welding Neck: las butt-weld leher tirus untuk tekanan/suhu tinggi & beban siklik; Slip-On: pipa masuk ke dalam flange lalu dilas fillet (tekanan rendah-menengah, murah); RTJ: memakai cincin gasket logam dalam alur khusus untuk layanan tekanan/suhu ekstrem", "—", "—"),
    ("C11", "Jelaskan apa yang dimaksud dengan Direct Assessment (ECDA/ICDA/SCCDA) sebagai alternatif ILI dalam Baseline Assessment Plan API 1160 untuk pipa yang tidak bisa di-pig (unpiggable pipeline).", "Dok 5, Hal. 25 & 29–30",
     "Metode penilaian integritas terstruktur yang menggabungkan pengumpulan data historis, survei tidak langsung di permukaan tanah (CIPS/DCVG), penggalian verifikasi langsung (direct examination), dan evaluasi pasca-inspeksi", "—", "—"),
    ("C12", "Jelaskan mengapa penggunaan Ball Valve atau Gate Valve pada bukaan 25% secara terus-menerus akan mempercepat kegagalan katup.", "Dok 6, Hal. 6–8 & 15",
     "Bukaan parsial memicu kecepatan jet fluida lokal sangat tinggi dan turbulensi/kavitasi yang cepat mengikis tepi disc/bola serta soft seat (erosion/wire-drawing) hingga katup gagal menutup rapat (internal leakage)", "—", "—"),
    ("C13", "Susun tiga langkah diagnostik sistematis apabila sebuah Pneumatic Control Valve menunjukkan gejala stroke time terlalu lambat saat menutup.", "Dok 6, Hal. 18–20",
     "(1) Periksa tekanan dan kebersihan suplai udara instrumen serta filter-regulator, (2) Uji respons positioner/solenoid dan periksa kebocoran diafragma aktuator, (3) Periksa kekencangan gland packing serta korosi/pelumasan stem", "—", "—"),
    ("C14", "Jelaskan bahaya akumulasi air hujan di atas dek External Floating Roof (EFR) pada AST dan bagaimana sistem pencegahannya.", "Dok 7, Hal. 16–19 (Slide 31–38)",
     "Air hujan berlebih menambah beban mati tak simetris sehingga dek apung bisa miring, macet pada rim seal, hingga tenggelam (sinking roof). Pencegahannya melalui inspeksi rutin sistem roof drain agar tidak tersumbat/bocor", "—", "—"),
    ("C15", "Mengacu tabel 'Oil Loss by Drips and Drops' (1 tetes/10 detik = 40 galon/tahun), jika terdapat 5 titik kebocoran serupa di area tank farm dengan harga minyak $4,00/galon, hitung total kerugian finansial per tahun.", "Dok 7, Hal. 11 (Slide 22)",
     "$800 USD per tahun (200 galon/tahun)", "Akumulasi kebocoran kecil dari banyak titik sambungan tetap bernilai ekonomis dan lingkungan signifikan.",
     "5 titik × 40 gal/th = 200 gal/th; 200 × $4,00 = $800 USD/th."),
    ("C16", "Mengapa inspeksi pelat dasar AST menggunakan metode MFL (Magnetic Flux Leakage) floor scanner dipadukan dengan UT verifikasi (interval ~10 tahun menurut API 653)?", "Dok 8, Hal. 18 & Dok 7, Hal. 23",
     "MFL mampu memindai 100% luas pelat dasar secara cepat untuk mendeteksi pitting sisi bawah (soil-side corrosion) yang tak terlihat dari atas, lalu UT digunakan untuk mengukur ketebalan sisa aktual secara presisi pada titik anomali", "—", "—"),
    ("C17", "Sebuah Pressure Vessel memiliki t_actual = 8,0 mm, t_min = 3,5 mm, dan Corrosion Rate = 0,25 mm/tahun. Hitung Remaining Life dan interval inspeksi internal maksimum menurut API 510.", "Dok 8, Hal. 21–22",
     "RL = 18,0 tahun; Interval inspeksi maksimum = 9,0 tahun", "API 510 menetapkan interval inspeksi internal maksimal adalah nilai terkecil antara ½ RL atau 10 tahun.",
     "RL = (8,0 - 3,5) / 0,25 = 18,0 th; ½ RL = 9,0 th (< 10 th) → Interval = 9,0 tahun."),
    ("C18", "Mengapa pada perbandingan bentuk dasar tangki Surge Tank T-101, tipe Cone-Up Bottom dan Flat Bottom kurang efektif untuk menangani fluida berkandungan pasir tinggi?", "Dok 8, Hal. 28",
     "Flat bottom menahan pasir merata di seluruh pelat tanpa arah aliran drainase, sedangkan cone-up mengarahkan pasir ke tepi keliling dinding sehingga menyulitkan pengurasan menyeluruh dibanding cone-down yang terpusat ke satu titik drain", "—", "—"),
    ("C19", "Jelaskan peran elektroda referensi Cu/CuSO₄ (Copper/Copper Sulfate Electrode - CSE) dalam pengukuran potensial sistem Cathodic Protection di tanah.", "Dok 9, Hal. 3 & 10",
     "Menyediakan potensial acuan yang stabil dan konstan agar beda potensial elektrokimia antara struktur baja dan tanah (pipe-to-soil potential) dapat diukur secara objektif terhadap ambang -850 mV", "—", "—"),
    ("C20", "Mengapa pengukuran Instantaneous-Off Potential (E_off) lebih akurat daripada On-Potential (E_on) dalam memverifikasi kecukupan proteksi katodik?", "Dok 9, Hal. 11",
     "Karena saat arus rectifier diputus sesaat (instant-off), kesalahan jatuh tegangan akibat hambatan tanah (IR drop) hilang sehingga yang terbaca adalah potensial polarisasi murni pada antarmuka logam-elektrolit", "—", "—"),
]

paket_r = [
    ("R1", "Tuliskan rumus matematis nilai ketakseimbangan (U) dalam hubungannya dengan massa tak seimbang (m, r) dan eksentrisitas pusat massa (M, e).", "Dok 1, Hal. 3",
     "U = m · r = M · e (satuan gr·mm atau kg·µm)", "Persamaan dasar yang menghubungkan massa koreksi di tepi rotor dengan pergeseran pusat gravitasi rotor total.", "—"),
    ("R2", "Sebutkan tiga jenis ketakseimbangan massa pada rotor mesin berputar.", "Dok 1, Hal. 5",
     "Ketakseimbangan statik (static unbalance), ketakseimbangan kopel (couple unbalance), dan ketakseimbangan dinamik (dynamic unbalance)", "—", "—"),
    ("R3", "Sebutkan tiga rezim pelumasan yang tergambar pada Kurva Stribeck dari nilai parameter terkecil hingga terbesar.", "Dok 2, Hal. 12",
     "Boundary lubrication, Mixed lubrication, dan Hydrodynamic (Full-film) lubrication", "—", "—"),
    ("R4", "Sebutkan tiga penyusun utama dari pelumas semi-padat (Grease).", "Dok 2, Hal. 10 & Dok 3, Hal. 9",
     "Base oil (minyak dasar), Thickener (pengental/sabun), dan Additives (paket aditif)", "—", "—"),
    ("R5", "Apa singkatan dari TAN dan TBN dalam analisis kondisi oli, dan mana yang nilainya naik saat oli teroksidasi?", "Dok 3, Hal. 8",
     "TAN = Total Acid Number; TBN = Total Base Number. Nilai yang naik saat oli teroksidasi adalah TAN", "—", "—"),
    ("R6", "Tuliskan kepanjangan dari standar CIL dalam pelaksanaan perawatan mandiri pelumasan oleh operator.", "Dok 3, Hal. 21 & 27",
     "Cleaning, Inspection, and Lubrication (Pembersihan, Inspeksi, dan Pelumasan)", "—", "—"),
    ("R7", "Sebutkan kode ASME B31 untuk Process Piping dan Power Piping.", "Dok 4, Hal. 5",
     "Process Piping = ASME B31.3; Power Piping = ASME B31.1", "—", "—"),
    ("R8", "Apa kepanjangan dari CUI dan pada kisaran jenis pipa berinsulasi manakah fenomena ini sering terjadi?", "Dok 4, Hal. 9–10",
     "CUI = Corrosion Under Insulation; sering terjadi pada pipa baja karbon berinsulasi pada suhu operasi menengah yang mengalami kebocoran jacketing/masuknya air", "—", "—"),
    ("R9", "Sebutkan singkatan ROW pada jalur transmisi pipeline beserta arti fungsionalnya.", "Dok 5, Hal. 13 (Slide 25)",
     "ROW = Right-of-Way, yaitu koridor jalur tanah bebas hambatan di atas dan sekitar pipa transmisi untuk akses inspeksi, pemeliharaan, dan keselamatan", "—", "—"),
    ("R10", "Sebutkan tiga kategori besar Pig pada operasi Pipeline Pigging.", "Dok 5, Hal. 20–23",
     "Utility Pigs (Cleaning & Sealing), In-Line Inspection (ILI) / Smart Pigs, dan Gel Pigs", "—", "—"),
    ("R11", "Katup jenis manakah (Gate atau Globe) yang dirancang khusus untuk isolasi On/Off dengan rugi tekanan rendah, dan manakah yang dirancang untuk pengaturan aliran (throttling)?", "Dok 6, Hal. 6–7",
     "Isolasi On/Off (ΔP rendah) = Gate Valve; Pengaturan aliran (throttling) = Globe Valve", "—", "—"),
    ("R12", "Berapakah batas tekanan desain maksimum (psig) untuk kategori Aboveground Storage Tank (AST) menurut API 650?", "Dok 7, Hal. 1 & 8",
     "Kurang dari 2,5 psig (≤ 2,5 psig)", "—", "—"),
    ("R13", "Sebutkan standar inspeksi in-service untuk Pressure Vessel dan standar inspeksi in-service untuk Aboveground Storage Tank.", "Dok 8, Hal. 3",
     "Pressure Vessel = API 510; Aboveground Storage Tank = API 653", "—", "—"),
    ("R14", "Tuliskan rumus dasar perhitungan Corrosion Rate (CR) dan Remaining Life (RL) pada pipa maupun bejana tekan.", "Dok 4, Hal. 21 & Dok 8, Hal. 16",
     "CR = (t_sebelumnya - t_aktual) / Δt; RL = (t_aktual - t_minimum) / CR", "—", "—"),
    ("R15", "Berapakah nilai ambang batas potensial proteksi baja karbon terhadap elektroda referensi Cu/CuSO₄ pada sistem Cathodic Protection?", "Dok 9, Hal. 3",
     "Lebih negatif atau sama dengan -850 mV (E ≤ -850 mV vs Cu/CuSO₄)", "—", "—"),
]

paket_p = [
    ("P1", "Sebuah rotor pompa bermassa M = 40 kg beroperasi pada n = 1.800 rpm dengan kelas kualitas keseimbangan ISO G 6,3. Hitung: (a) e_per (g·mm/kg), (b) total ketakseimbangan sisa izin U_per (g·mm), dan (c) massa koreksi maksimum yang masih diizinkan pada radius koreksi r = 200 mm (gram).", "Dok 1, Hal. 3 & 15",
     "(a) e_per = 33,42 g·mm/kg; (b) U_per = 1.336,90 g·mm; (c) m_max = 6,68 gram", "Mengintegrasikan grafik kelas kualitas ISO G dengan perhitungan massa unbalance total pada radius spesifik.",
     "ω = 2π(1.800)/60 = 188,50 rad/s; e_per = 6.300/188,50 = 33,42 g·mm/kg; U_per = 40 × 33,4225 = 1.336,90 g·mm; m_max = 1.336,90 / 200 = 6,68 g."),
    ("P2", "Mengapa hasil in-shop balancing yang sudah memenuhi kelas ISO G 2,5 masih dapat menunjukkan getaran unbalance tinggi saat dipasang kembali di lapangan?", "Dok 1, Hal. 8–10",
     "Karena kekakuan fondasi/pedestal aktual berbeda, adanya kesalahan pemasangan kopling/pasak (keyway), eksentrisitas pemasangan (runout), atau perubahan deformasi termal saat beroperasi penuh—sehingga kadang diperlukan trim field balancing (in-situ)", "—", "—"),
    ("P3", "Analisis lintas-fenomena: Bagaimana kontaminasi air bebas (water ingress) sebesar 0,5% pada oli gearbox dapat memicu kegagalan berantai mencakup korosi, oksidasi, dan keausan fatigue pada bearing?", "Dok 2, Hal. 16–17 & 20",
     "Air memecah kekuatan film hidrodinamik (memicu kontak asperity/fatigue lebih cepat), mengkatalisis reaksi oksidasi oli dan menghidrolisis aditif (menghasilkan asam/sludge), serta memicu korosi pitting dan penggetasan hidrogen pada baja raceway bearing", "—", "—"),
    ("P4", "Pada kasus motor 220 kW overheating (Dok 2 Hal. 24–25), buatlah matriks keputusan tindakan segera antara: (a) langsung menambah grease baru, vs (b) stop mesin/LOTO dan inspeksi fisik.", "Dok 2, Hal. 24–25",
     "Pilihan (a) DILARANG karena jika akar masalahnya adalah over-greasing (purge tersumbat) atau misalignment, penambahan grease justru memperparah churning dan menjebol seal/bearing. Pilihan (b) WAJIB dilakukan sesuai langkah 1 (LOTO), verifikasi data, inspeksi grease, dan cek alignment", "—", "—"),
    ("P5", "Sebuah bantalan bola berputar pada 1.200 rpm dengan kapasitas beban dinamis C = 45.000 N dan beban ekuivalen P = 3.000 N. Hitung umur lelah teoritis L_h dalam jam dan hari (operasi 24 jam/hari). Jika di lapangan bearing ini gagal di hari ke-1.200 dengan suhu operasi 55°C, jelaskan 2 faktor non-beban yang paling mungkin memperpendek umurnya.", "Dok 3, Hal. 35–36",
     "L_h = 46.875 jam = 1.953,13 hari. Faktor non-beban: kesalahan interval/takaran pelumasan (under/over-greasing) dan kontaminasi partikel/air (ISO 4406 buruk)", "Suhu 55°C masih di bawah batas oksidasi 65°C sehingga kegagalan dini umumnya berasal dari kontaminasi atau manajemen relubrikasi.",
     "L_h = [10⁶ / (60×1.200)] × (45.000/3.000)³ = 13,8889 × 3.375 = 46.875 jam = 1.953,13 hari."),
    ("P6", "Rancang integrasi 3 teknologi PdM/PT&I untuk gearbox kritis yang memadukan keunggulan sensor online (WearSens®), analisis oli lab (ASTM D6224 & ISO 4406), dan analisis vibrasi.", "Dok 3, Hal. 22–26",
     "Sensor online WearSens memantau lonjakan konduktivitas (debris/asam) dan permitivitas (air/aditif) secara real-time untuk menangkap Point P terawal; uji lab berkala memverifikasi viskositas/TAN/ISO 4406 secara kuantitatif; analisis vibrasi/ultrasonik mengonfirmasi dampak mekanis pada gigi dan bearing sebelum mencapai Point F", "—", "—"),
    ("P7", "Jelaskan bagaimana penerapan 12 Elemen ICML 55.1 secara simultan mampu meningkatkan Leading KPI sekaligus Lagging KPI dalam siklus PDCA.", "Dok 3, Hal. 15 & 30–33",
     "Elemen 1–6 (pelatihan, kesiapan mesin, 5S, SOP/CIL) meningkatkan Leading KPI (PM compliance >90%, kebersihan ISO 4406); Elemen 7–11 (inspeksi, oil analysis, filtrasi) menangkap anomali dini; hasilnya menurunkan breakdown darurat (<10%) serta menaikkan MTBF dan OEE (Lagging KPI)", "—", "—"),
    ("P8", "Pada studi kasus elbow pulverizer PLTU (Dok 4), mengapa mengganti material elbow dengan baja lebih keras saja tanpa mengubah geometri belokan tetap kurang optimal, dan bagaimana solusi rekayasa terpadu dirumuskan?", "Dok 4, Hal. 25–28",
     "Karena sudut tumbukan kritis 20° dan kecepatan partikel 1,914 m/s pada radius belokan sempit tetap memusatkan energi tumbukan di extrados. Solusi terpadu menggabungkan pelapisan keramik/hard-facing tahan abrasi, redesain long-radius/wear-back pocket, serta monitoring UT berkala pada CML extrados", "—", "—"),
    ("P9", "Bandingkan strategi integritas antara segmen pipa proses yang mengalami korosi merata (uniform corrosion) dengan segmen yang mengalami retak lelah (vibration fatigue crack) ditinjau dari panjang interval P-F-nya.", "Dok 4, Hal. 18–19",
     "Korosi merata memiliki interval P-F panjang (bulanan–tahunan) sehingga efektif dipantau dengan UT thickness (CBM) dan dihitung RL-nya; sedangkan vibration fatigue memiliki P-F sangat pendek (retak merambat cepat hingga patah) sehingga wajib dicegah secara Proaktif melalui bracing, peredaman pulsasi, dan eliminasi resonansi", "—", "—"),
    ("P10", "Seorang insinyur pipeline menemukan cacat kombinasi 'Kinked Dent disertai Gouge' sedalam 15% tebal dinding pada segmen pipa gas di area HCA. Berdasarkan prinsip Defect Assessment dan Tabel 2-3, jelaskan mengapa grinding saja dilarang dan metode perbaikan apa yang wajib dipilih.", "Dok 5, Hal. 25–28",
     "Kinked dent + gouge menciptakan konsentrasi tegangan ekstrem dan retak mikro tersembunyi (kategori Severe/Extreme) yang berisiko pecah seketika. Grinding saja justru makin menipiskan dinding tanpa menghilangkan distorsi; wajib dilakukan penggantian segmen (cut-out) atau pemasangan Type B pressure-containing full-encirclement welded sleeve setelah penurunan tekanan aman", "—", "—"),
    ("P11", "Jelaskan keterkaitan antara Surveillance/Air Patrol, Signs & Markers, dan Integrity Management Program (API 1160) dalam melindungi pipa dari ancaman third-party damage di area HCA.", "Dok 5, Hal. 15–18 & 28–30",
     "Signs & markers memberi peringatan pasif kepada publik/kontraktor; Air Patrol & surveillance memberi deteksi aktif bulanan terhadap alat berat/konstruksi ilegal; API 1160 mengintegrasikan keduanya dengan evaluasi risiko HCA, penguatan pelindung mekanis, dan sosialisasi publik terukur", "—", "—"),
    ("P12", "Analisis akar penyebab: Sebuah Control Valve baru dengan aktuator pneumatik menunjukkan osilasi bukaan terus-menerus (hunting) pada sistem kontrol aliran. Sebutkan tiga penyebab potensial lintas komponen (kontrol, aktuator, mekanis katup) dan cara memverifikasinya.", "Dok 6, Hal. 12 & 16–19",
     "(1) Kontrol: tuning PID/positioner terlalu agresif atau kebocoran sinyal udara; (2) Aktuator: ukuran aktuator kurang daya/suplai udara berfluktuasi; (3) Mekanis katup: gesekan stem packing terlalu tinggi memicu stick-slip. Verifikasi dilakukan melalui uji stroke/signature valve diagnostic dan pemeriksaan tekanan suplai", "—", "—"),
    ("P13", "Mengapa katup pengaman (Safety Relief Valve / SRV) dan Emergency Shutdown Valve (ESD) diwajibkan menjalani pengujian berkala (proof test / partial stroke test) meskipun tidak pernah menunjukkan gejala kebocoran eksternal?", "Dok 6, Hal. 4, 11 & 18",
     "Karena keduanya adalah perangkat proteksi pasif (hidden failure) yang tetap diam saat operasi normal; tanpa pengujian berkala (pop-test/stroke-test), kemacetan internal akibat korosi atau deposit baru akan terungkap saat kondisi darurat terjadi", "—", "—"),
    ("P14", "Susun prosedur ringkas penggantian stem packing pada katup yang mengalami external leakage dengan memanfaatkan fitur Back Seat secara aman, serta jelaskan mengapa penggantian saat bertekanan tetap harus dihindari bila isolasi memungkinkan.", "Dok 6, Hal. 5 & 23",
     "Buka katup penuh hingga stem menekan back seat untuk mereduksi tekanan pada kotak packing, kendurkan gland follower, keluarkan packing lama, pasang ring packing baru berselang-seling sambungannya (staggered), lalu kencangkan bertahap. Tetap disarankan isolasi & depresurisasi penuh karena back seat bisa aus dan bocor mendadak", "—", "—"),
    ("P15", "Sebuah tangki penyimpanan minyak mentah AST berusia 15 tahun dijadwalkan menjalani Out-of-Service Maintenance menurut EEMUA 159. Bagaimana Anda menyeimbangkan kebutuhan inspeksi MFL pelat dasar (API 653) dengan upaya menekan Total Life-Cycle Cost (terutama Indirect Cost)?", "Dok 7, Hal. 27–30",
     "Lakukan pre-planning menyeluruh (pengadaan material pelat patch, tim MFL/UT, dan izin gas-freeing sebelum shutdown), gunakan teknik pembersihan mekanis/sludge recovery cepat untuk memangkas durasi out-of-service (menekan lost storage opportunity), dan terapkan lining API 652 + CP API 651 agar interval out-of-service berikutnya lebih panjang", "—", "—"),
    ("P16", "Sebuah Pressure Vessel memiliki ellipsoidal head non-standar dengan rasio D/2h = 1,8, OD = 1.000 mm, P = 250 psig, S = 17.500 psi, dan efisiensi las E = 0,85. Hitung faktor geometri K dan ketebalan minimum head (t_min,head) dalam mm.", "Dok 8, Hal. 21",
     "K = 0,8733; t_min,head = 7,24 mm", "Menghitung faktor K untuk rasio D/2h bukan 2,0 lalu mensubstitusikannya ke persamaan ASME Sec. VIII Div. 1.",
     "K = (1/6)[2 + (1,8)²] = 5,24/6 = 0,8733. t_min = (250×1.000×0,87333) / [2(17.500)(0,85) + 2(250)(0,87333 - 0,1)] = 218.333,33 / (29.750 + 386,67) = 7,24 mm."),
    ("P17", "Pada studi kasus Surge Tank T-101 (Dok 8), jelaskan sinergi tiga tingkat strategi perawatan (PdM, Proactive Desain Tangki, dan Proactive Material Pompa) yang dilakukan secara bersamaan.", "Dok 8, Hal. 26–31",
     "(1) PdM: thermography berkala memantau ketinggian endapan pasir secara on-stream agar desanding tepat waktu; (2) Proactive Tangki: redesain cone-down bottom memudahkan pengurasan pasir total; (3) Proactive Pompa: upgrade material API 610 S-5 ke S-6 (12% Cr) meningkatkan ketahanan abrasi impeller jika sisa pasir lolos ke hilir", "—", "—"),
    ("P18", "Bandingkan konsekuensi kegagalan dan filosofi pengujian ulang (hydrotest vs NDT) antara Atmospheric Tank (API 653) dan Pressure Vessel (API 510) setelah dilakukan perbaikan las mayor pada shell.", "Dok 8, Hal. 3 & 13–15; Dok 7, Hal. 4 & 20",
     "PV menyimpan energi ekspansi gas/fluida bertekanan sangat tinggi sehingga las mayor wajib 100% RT/UT dan hydrotest bertekanan terkontrol (suhu air di atas MDMT); AST bertekanan hidrostatis sehingga diuji pengisian air penuh (hydrostatic fill test) disertai evaluasi settlement fondasi dan vacuum box test untuk lasan dasar", "—", "—"),
    ("P19", "Sebuah jalur pipa baja berproteksi ICCP melintas sejajar dengan jalur rel kereta listrik DC. Hasil pengukuran berkala di satu Test Station menunjukkan fluktuasi potensial menuju -600 mV (lebih positif). Diagnosis fenomena apa yang terjadi dan usulkan dua solusi proaktifnya.", "Dok 9, Hal. 12–13",
     "Diagnosis: Interferensi Stray Current (arus liar DC dari rel kereta listrik) di mana titik pengukuran merupakan zona keluarnya arus (discharge/anodic zone) yang memicu korosi pitting sangat cepat. Solusi proaktif: pemasangan electrical drainage bond (ikatan drainase terarah kembali ke gardu traksi) serta pemasangan insulating flange/coating tahan tinggi di zona persilangan", "—", "—"),
    ("P20", "Mengapa menaikkan arus keluaran Transformer Rectifier secara berlebihan hingga potensial pipa mencapai -1.500 mV vs Cu/CuSO₄ bukanlah praktik perawatan yang baik bagi baja pipa berkekuatan tinggi berlapis coating FBE?", "Dok 9, Hal. 14–17",
     "Potensial terlalu negatif (overprotection) memicu reduksi air menghasilkan gas hidrogen dan ion OH⁻ (alkalin tinggi) di permukaan baja, yang menyebabkan lepasnya ikatan lapisan FBE (cathodic disbondment) serta difusi atom hidrogen ke dalam baja yang memicu retak getas (hydrogen embrittlement)", "—", "—"),
]

assert len(paket_b) == 25
assert len(paket_c) == 20
assert len(paket_r) == 15
assert len(paket_p) == 20


def render_pack_questions(title, subtitle, items):
    q_html = []
    for code, q, src, *_ in items:
        q_html.append(
            f'<div class="q-item">'
            f'<div class="q-text"><span class="q-num">{code}.</span> {q}</div>'
            f'<div class="q-src">[Sumber materi: {src}]</div>'
            f'</div>'
        )
    return f'<h2 class="doc-title">{title}</h2><p style="font-size:8.4pt; margin:2pt 0 8pt 0; color:#4a5568;">{subtitle}</p>' + "".join(q_html)


def render_pack_answers(title, items):
    a_html = []
    for code, _, src, ans, exp, calc in items:
        calc_html = f'<div class="ans-detail"><strong>Perhitungan / Diagnosis:</strong> {calc}</div>' if calc != "—" else ""
        a_html.append(
            f'<div class="ans-item">'
            f'<div class="ans-head">{code} — Jawaban Akhir: {ans}</div>'
            f'<div class="ans-detail"><strong>Pembahasan:</strong> {exp}</div>'
            f'{calc_html}'
            f'<div class="ans-ref">Referensi: {src}</div>'
            f'</div>'
        )
    return f'<h3 class="sub-title">{title}</h3>' + "".join(a_html)


html_part5 = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="eas_style.css">
<title>Tahap 4 &amp; Tahap 5 — Audit Cakupan &amp; Paket Ujian Tambahan</title>
</head>
<body>

<h1 class="stage-title">TAHAP 4 — TABEL PEMERIKSAAN CAKUPAN MATERI (AUDIT 100%)</h1>
<div class="instruction-box">
    <strong>Verifikasi Kelengkapan:</strong> Seluruh 9 dokumen perkuliahan (total <strong>253 halaman</strong>) telah diaudit dari halaman pertama hingga terakhir. Setiap konsep utama, rumus, tabel, grafik, standar internasional (ISO, ASTM, ASME, API, ICML, EEMUA, NACE), serta studi kasus lapangan telah diujikan secara proporsional pada <strong>200 Soal Paket Utama (Paket A)</strong> dan diperkuat oleh <strong>80 Soal Paket Tambahan (Paket B, C, Remedial, dan Pengayaan)</strong> dengan total <strong>280 soal unik</strong>.
</div>

<table>
    <thead>
        <tr>
            <th style="width:7%;">Kode</th>
            <th style="width:24%;">Nama Dokumen Materi</th>
            <th style="width:9%;">Jml Hal.</th>
            <th style="width:10%;">Rentang</th>
            <th style="width:15%;">Paket Utama (A)</th>
            <th style="width:18%;">Paket Tambahan (B/C/R/P)</th>
            <th style="width:6%;">Total</th>
            <th style="width:11%;">Status Audit</th>
        </tr>
    </thead>
    <tbody>
        {''.join(audit_rows_html)}
        <tr style="background:#edf2f7; font-weight:bold;">
            <td colspan="2" style="text-align:right;">TOTAL KESELURUHAN (9 DOKUMEN)</td>
            <td style="text-align:center;">253 Hal.</td>
            <td style="text-align:center;">100%</td>
            <td>200 Soal (No. 1–200)</td>
            <td>80 Soal (B25+C20+R15+P20)</td>
            <td style="text-align:center;">280</td>
            <td style="text-align:center;"><span class="status-ok">LENGKAP 100%</span></td>
        </tr>
    </tbody>
</table>

<h1 class="stage-title page-break">TAHAP 5 — PAKET UJIAN TAMBAHAN (80 SOAL UNIK + KUNCI LENGKAP)</h1>
<div class="instruction-box">
    <strong>Struktur Paket Tambahan:</strong><br>
    • <strong>Paket B (Paralel Setara EAS — 25 Soal):</strong> Variasi angka, konteks, dan soal setara ujian akhir dari seluruh 9 dokumen.<br>
    • <strong>Paket C (Prediksi EAS Terpadu — 20 Soal):</strong> Fokus pada topik berfrekuensi ujian tinggi, standar kode, dan perhitungan utama.<br>
    • <strong>Paket Remedial (Penguatan Konsep Dasar — 15 Soal):</strong> Fokus pada definisi inti, klasifikasi, rumus pokok, dan batas standar.<br>
    • <strong>Paket Pengayaan (Analisis &amp; Studi Kasus Lanjutan — 20 Soal):</strong> Soal HOTS lintas-modul, perhitungan lanjutan ASME/ISO, dan RCA.<br>
    <em>Kunci jawaban dan pembahasan lengkap untuk keempat paket disajikan di bagian akhir tahap ini.</em>
</div>

{render_pack_questions("Paket B — Ujian Paralel Setara EAS (25 Soal: B1–B25)", "Mencakup seluruh 9 modul secara proporsional dengan variasi numerik dan skenario baru.", paket_b)}
{render_pack_questions("Paket C — Prediksi EAS Terpadu (20 Soal: C1–C20)", "Fokus pada soal prioritas tinggi: perhitungan kunci, standar kode, dan diagnosis lapangan.", paket_c)}
{render_pack_questions("Paket Remedial — Penguatan Konsep Dasar (15 Soal: R1–R15)", "Dirancang untuk memantapkan definisi, klasifikasi, rumus dasar, dan kriteria batas standar.", paket_r)}
{render_pack_questions("Paket Pengayaan — Studi Kasus & Analisis Lanjutan (20 Soal: P1–P20)", "Soal penalaran tingkat tinggi (HOTS), perhitungan multi-tahap, dan integrasi lintas-materi.", paket_p)}

<h1 class="stage-title page-break">KUNCI JAWABAN &amp; PEMBAHASAN — PAKET TAMBAHAN (80 SOAL)</h1>
{render_pack_answers("Kunci & Pembahasan Paket B (B1–B25)", paket_b)}
{render_pack_answers("Kunci & Pembahasan Paket C (C1–C20)", paket_c)}
{render_pack_answers("Kunci & Pembahasan Paket Remedial (R1–R15)", paket_r)}
{render_pack_answers("Kunci & Pembahasan Paket Pengayaan (P1–P20)", paket_p)}

</body>
</html>
"""

with open("eas_tmp_part_05.html", "w", encoding="utf-8") as f:
    f.write(html_part5)

html_to_pdf("eas_tmp_part_05.html", "eas_tmp_part_05.pdf")
r5 = PdfReader("eas_tmp_part_05.pdf")
print(f"Part 5 generated successfully: {len(r5.pages)} pages (Audit + 80 Extra Questions & Keys)")

