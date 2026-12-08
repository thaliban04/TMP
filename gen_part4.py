from pypdf import PdfReader
from render_pdf import html_to_pdf

# Verify all numeric calculations for Q101-200
assert round((8.2 - 7.4) / 4, 2) == 0.20
assert round((7.4 - 5.0) / 0.20, 1) == 12.0
assert round(7.4 - 0.20 * 1.5, 2) == 7.10
assert round((37.2 - 2.70) / 37.2 * 100, 2) == 92.74
assert (1 * 254, 1.5 * 254, 3 * 254) == (254, 381.0, 762)
assert (2 * 1200 * 3.50, 2 * 4500) == (8400.0, 9000)
assert min(5, 16 / 4) == 4.0
t_shell_183 = (200 * 400) / (16000 * 0.85 + 0.4 * 200)
assert round(t_shell_183, 2) == 5.85
K_184 = (1 / 6) * (2 + 2.0 ** 2)
assert K_184 == 1.0
t_head_184 = (200 * 800 * K_184) / (2 * 16000 * 1.0 + 2 * 200 * (K_184 - 0.1))
assert round(t_head_184, 2) == 4.94
rl_185 = (9.50 - 3.25) / 0.125
assert rl_185 == 50.0 and min(0.5 * rl_185, 10) == 10
assert abs(-810 - (-685)) == 125

answers_101_200 = [
    # === DOKUMEN 4 (Q101 - Q106) ===
    (101, "CML = Corrosion Monitoring Location (atau Condition Monitoring Location). Alasan: agar data pengukuran ketebalan UT dari waktu ke waktu selalu merepresentasikan titik geometri yang identik sehingga perhitungan laju korosi (CR) akurat dan bebas bias lokasi",
     "Jika posisi probe UT berpindah-pindah antar jadwal inspeksi, variasi ketebalan fabrikasi pipa akan mengacaukan tren penipisan aktual (bahkan bisa menghasilkan CR negatif semu).",
     "—", "Dok 4, Hal. 20–21"),
    (102, "(a) CR = 0,20 mm/tahun; (b) Remaining Life = 12,0 tahun; (c) Proyeksi ketebalan 1,5 tahun kemudian = 7,10 mm",
     "Laju korosi (Corrosion Rate) menghitung kehilangan ketebalan per tahun; Remaining Life membagi margin ketebalan tersisa terhadap laju korosi; proyeksi ketebalan memprediksi tebal dinding pada jadwal inspeksi berikutnya.",
     "Rumus: CR = (t₁ - t₂) / Δt; RL = (t_act - t_req) / CR; t_proj = t_act - CR·Δt_next. Substitusi: Δt = 2026 - 2022 = 4 th → CR = (8,2 - 7,4) / 4 = 0,20 mm/th; RL = (7,4 - 5,0) / 0,20 = 12,0 th; t_proj = 7,4 - (0,20 × 1,5) = 7,10 mm.", "Dok 4, Hal. 21"),
    (103, "Persentase kehilangan ketebalan (metal loss) = 92,74% (hilang 34,50 mm dari 37,2 mm)",
     "Penipisan ekstrem hampir menembus seluruh dinding elbow (sisa hanya 2,70 mm atau 7,26%) menandakan erosi abrasif lokal yang sangat agresif pada sisi luar lengkungan (extrados).",
     "Rumus: %Metal Loss = [(t_awal - t_akhir) / t_awal] × 100%. Substitusi: [(37,2 - 2,70) / 37,2] × 100% = (34,50 / 37,2) × 100% = 92,74%.", "Dok 4, Hal. 22–24"),
    (104, "Hipotesis kekerasan rendah gugur karena material elbow (155–220 HV) lebih keras dari batubara (59 HGI) dan struktur grafit tipe V sesuai standar. Simulasi CFD ANSYS membuktikan mekanisme kegagalan dominan adalah erosi abrasif terlokalisasi akibat tumbukan partikel serbuk batubara berkecepatan tinggi pada sudut kritis di zona extrados elbow",
     "Pada aliran dua fasa padat-gas (serbuk batubara + udara), inersia partikel membuat serbuk gagal mengikuti belokan tajam dan terus-menerus mengikis dinding luar elbow.",
     "Diagnosis akhir: Erosi abrasif lokal (solid particle erosion) pada extrados elbow, diperparah geometri belokan dan sudut tumbukan.", "Dok 4, Hal. 23–25"),
    (105, "Laju erosi puncak (4,9548 × 10⁻¹¹ m³/s) terjadi pada sudut tumbukan 20°. Saat sudut tumbukan diperbesar menuju 80°, laju erosi menurun signifikan",
     "Pola puncak erosi pada sudut dangkal (20°–30°) merupakan ciri khas perilaku erosi material ulet/semi-ulet di mana mekanisme pemotongan mikro (micro-cutting/ploughing) oleh partikel abrasif paling efektif.",
     "—", "Dok 4, Hal. 25"),
    (106, "Alasan penambalan silikon tidak tepat: silikon tidak memiliki kekuatan struktural maupun ketahanan abrasi terhadap aliran serbuk batubara 80°C sehingga hanya menunda kebocoran sesaat. Rekomendasi: Korektif = Section replacement (ganti elbow); CBM = UT thickness monitoring berkala pada CML extrados; Proaktif = aplikasi hard coating/ceramic lining tahan aus serta redesain geometri (long-radius bend / wear back)",
     "Penanganan tuntas membutuhkan kombinasi pemulihan integritas fisik (korektif), pemantauan laju penipisan (CBM), dan modifikasi material/desain untuk menghilangkan akar masalah erosi (proaktif).",
     "—", "Dok 4, Hal. 22 & 26–28"),

    # === DOKUMEN 5 (Q107 - Q130) ===
    (107, "Lima dari tujuh komponen utama pipeline: Pig launcher, Straight pipe, Flange, Block valve, Bend/elbow (pilihan lain: Tee, Pig receiver)",
     "Sistem transmisi pipeline membutuhkan fasilitas peluncur dan penerima pig (launcher/receiver) agar pembersihan internal dan inspeksi ILI dapat dijalankan tanpa menghentikan operasi jangka panjang.",
     "—", "Dok 5, Hal. 1 (Slide 1–2)"),
    (108, "NPS = Nominal Pipe Size (ukuran nominal pipa dalam inci). Fungsi Schedule Number: menentukan ketebalan dinding pipa; untuk nilai NPS yang sama, diameter luar (OD) tetap konstan sehingga semakin besar angka Schedule (dinding makin tebal), diameter dalam (ID) pipa akan semakin kecil",
     "Standar konsistensi OD per NPS memungkinkan fitting dan flange terpasang seragam meskipun ketebalan dinding (Schedule 40, 80, 160) berubah mengikuti kebutuhan tekanan operasi.",
     "—", "Dok 5, Hal. 2 (Slide 3–4)"),
    (109, "(a) ASME B36.10M: Welded and seamless wrought steel pipe (baja karbon); (b) ASME B36.19M: Stainless steel pipe; (c) API SPEC 5L: Line pipe (pipa transmisi migas); (d) ASTM A 106: Seamless carbon steel pipe untuk layanan temperatur tinggi (high-temperature service)",
     "Pemilihan standar pipa yang tepat memastikan kecocokan sifat mekanis, komposisi kimia, dan batas toleransi dimensi terhadap kondisi fluida dan suhu.",
     "—", "Dok 5, Hal. 2 (Slide 3)"),
    (110, "(a) Short Radius Elbow (1D) = 254 mm; (b) Long Radius Elbow (1,5D) = 381 mm; (c) Pipe Bend minimum (3D) = 762 mm",
     "Radius belokan yang lebih besar (≥ 3D pada pipe bend) menurunkan rugi tekanan (pressure drop), mengurangi laju erosi, dan menjadi syarat wajib agar Smart Pig dapat melintas tanpa tersangkut.",
     "Rumus: R = k × D (D = 254 mm). Substitusi: (a) 1 × 254 = 254 mm; (b) 1,5 × 254 = 381 mm; (c) 3 × 254 = 762 mm.", "Dok 5, Hal. 3 (Slide 6)"),
    (111, "Concentric Reducer: kedua ujung memiliki sumbu tengah (centerline) segaris (simetris kerucut); Eccentric Reducer: sumbu tengah bergeser (offset) sehingga satu sisi rata (flat on top untuk cegah kantong udara pada hisapan pompa, atau flat on bottom untuk drainase). Miter Bend: belokan pipa yang dibuat dengan memotong pipa lurus miring lalu mengelasnya membentuk 1–3 segmen bersudut",
     "Pemilihan tipe reducer mencegah kavitasi pompa (flat-on-top) atau akumulasi kondensat/sedimen, sedangkan miter bend umumnya dipakai untuk pipa berdiameter besar bertekanan rendah.",
     "—", "Dok 5, Hal. 4–5 (Slide 7–9)"),
    (112, "Penutup ujung pipa: Blind Flange. Menggunakan Stub End agar dapat berputar bebas: Lap Joint Flange",
     "Blind flange memudahkan akses inspeksi/ekspansi di masa depan, sedangkan Lap Joint flange memudahkan penyelarasan baut pada pipa baja tahan karat karena cincin flange-nya tidak bersentuhan langsung dengan fluida proses.",
     "—", "Dok 5, Hal. 5–6 (Slide 10–12)"),
    (113, "Rotary Motion: (b) Plug Valve. Sliding Motion: (a) Globe Valve dan (d) Needle Valve. Flexible Valve: (c) Pinch Valve dan (e) Diaphragm Valve",
     "Klasifikasi gerak ini mencerminkan konstruksi mekanisme penutupan aliran: berputar 90° (rotary), bergerak lurus naik-turun (sliding/linear), atau menjepit/melenturkan elemen elastomer (flexible).",
     "—", "Dok 5, Hal. 7–8 (Slide 13–15)"),
    (114, "Tujuan utama: memaksimalkan throughput/kapasitas salur, memperpanjang umur pakai pipa, serta menjamin keselamatan manusia dan kelestarian lingkungan. Perbedaan: Routine Maintenance terjadwal/berkala untuk mencegah gangguan, sedangkan Emergency Maintenance bersifat reaktif-segera untuk merespons kebocoran, pecah pipa, atau kondisi darurat",
     "—", "—", "Dok 5, Hal. 8 (Slide 16)"),
    (115, "Tiga aktivitas non-rutin: Trenching/penggalian, Hot tapping, Pipeline pigging (pilihan lain: pengelasan perbaikan, penggantian segmen). Tiga elemen Safety Management: Permit to Work (PTW), prosedur Confined Space, dan gas testing/LOTO/emergency response",
     "Aktivitas non-rutin memiliki profil risiko keselamatan dan ledakan lebih tinggi sehingga wajib dikendalikan melalui sistem izin kerja ketat.",
     "—", "Dok 5, Hal. 9–10 (Slide 17–19)"),
    (116, "Minimal 1 kali per tahun (tahunan) pada kondisi normal (lebih sering untuk sour gas: bulanan/2-bulanan). Ancaman utama yang dicegah: third-party interference / aktivitas penggalian pihak ketiga serta kebocoran atau kerusakan tanah di sepanjang ROW",
     "Kerusakan mekanis akibat aktivitas pihak ketiga (ekskavator/konstruksi tanpa izin) merupakan salah satu penyebab utama kegagalan katastrofis jalur pipeline darat.",
     "—", "Dok 5, Hal. 10 (Slide 20)"),
    (117, "Empat dari tujuh aspek persiapan: (1) Penentuan ruang lingkup & prosedur kerja, (2) Izin kerja/PTW & rencana keselamatan, (3) Ketersediaan material/suku cadang & alat berat, (4) Koordinasi operasi/penurunan tekanan & komunikasi pemilik lahan/regulator",
     "Persiapan matang menekan durasi downtime sekaligus mencegah insiden keselamatan selama eksekusi di lapangan terpencil.",
     "—", "Dok 5, Hal. 11 (Slide 21)"),
    (118, "(a) Pipeline patrol gas ASME B31.8 Class 4: setiap 3 bulan (4×/tahun); (b) Cathodic Protection monitoring: maksimal setiap 15 bulan (minimal 1×/tahun, rectifier bulanan); (c) Internal corrosion monitoring ASME B31.4: < 6 bulan (minimal 2×/tahun); (d) Relief valve pipa cairan: maksimal < 5 tahun (atau sesuai kode tahunan/berkala)",
     "Area Class 4 (kepadatan penduduk/gedung bertingkat tinggi) menuntut frekuensi patroli paling ketat dibanding Class 1–2 (tahunan) atau Class 3 (6 bulan).",
     "—", "Dok 5, Hal. 11–12 (Slide 22–24)"),
    (119, "Lebar umum ROW: 10–50 meter; Safety Zone: 30 meter (100 ft) di masing-masing sisi garis tengah pipa. Tiga fokus utama pemeliharaan ROW: (1) pengendalian vegetasi, (2) pengendalian erosi & stabilitas tanah, (3) koordinasi dengan pemilik lahan (landowner)",
     "Menjaga koridor ROW tetap bersih dari pepohonan berakar dalam dan terhindar dari erosi mempermudah patroli udara serta melindungi integritas lapisan coating pipa.",
     "—", "Dok 5, Hal. 13 (Slide 25–26)"),
    (120, "Karena rambu dipasang sebagai peringatan keberadaan jalur pipa secara umum (sering sedikit bergeser ke batas pagar/jalan agar tidak tertabrak), bukan penunjuk koordinat presisi; lokasi pasti tetap wajib ditentukan melalui line locating/call-before-you-dig. Fungsi utama: mencegah kerusakan pihak ketiga (third-party interference) dan memudahkan identifikasi darurat",
     "—", "—", "Dok 5, Hal. 13 & 15 (Slide 25, 29–30)"),
    (121, "Empat fokus monitoring lingkungan pasca-konstruksi: (1) reklamasi/vegetasi penutup tanah, (2) erosi lereng/sungai, (3) kualitas drainase & lahan basah, (4) pemulihan lahan pertanian/akses. Empat kondisi tak aman Surveillance Program: (1) aktivitas penggalian/konstruksi dekat ROW, (2) pipa terekspos/terkikis, (3) tanda kebocoran/perubahan warna vegetasi, (4) longsor/amblas tanah atau kerusakan rambu/pagar",
     "—", "—", "Dok 5, Hal. 14 & 16 (Slide 27–28, 31–32)"),
    (122, "(a) Geotechnical Problems: tanah longsor (landslide/slumping) dan erosi alur sungai/banjir (washout/erosion); (b) Signs of Foreign Activity: alat berat/ekskavator di sekitar ROW dan pembukaan lahan/konstruksi baru tanpa izin; (c) Evidence of Leaks: bercak minyak/genangan hidrokarbon dan perubahan warna/kematian vegetasi (dead/discolored vegetation) sepanjang jalur",
     "Patroli udara bulanan (Air Patrol) efektif memantau ratusan kilometer jalur pipa secara cepat dan menangkap ancaman dini sebelum berkembang menjadi pecah pipa.",
     "—", "Dok 5, Hal. 17–18 (Slide 33–36)"),
    (123, "Kepanjangan awal PIG: Pipeline Inspection Gauge. Dua tujuan utama: membersihkan bagian dalam pipa (wax, air, debris) dan melakukan inspeksi integritas internal (ILI) tanpa menghentikan aliran. Empat komponen Pig Launching Trap: Barrel (oversized/major barrel), Quick-opening closure, Kicker/bypass line, dan Pig signaler (serta full-bore isolation valve, vent/drain)",
     "Penggunaan full-bore ball/gate valve mutlak diperlukan pada jalur pigging agar pig tidak tersangkut saat melintas.",
     "—", "Dok 5, Hal. 19–20 & 24 (Slide 37–39, 48)"),
    (124, "Cleaning Pigs: membersihkan endapan padat/lilin/kerak dari dinding dalam pipa (contoh: wire brush pig, scraper/blade pig, foam pig). Sealing Pigs: menyekat dan mendorong fluida untuk pemisahan batch, dewatering, atau pengisian hydrotest (contoh: cup pig, disc/bi-directional pig, sphere pig)",
     "Kedua kelompok ini termasuk Utility Pigs yang digerakkan langsung oleh perbedaan tekanan fluida di dalam pipa.",
     "—", "Dok 5, Hal. 20–21 (Slide 40–42)"),
    (125, "Geometry Pigs (Caliper/Inertial): mendeteksi perubahan bentuk penampang (dent, ovality, tekukan/bend) dan memetakan koordinat 3D jalur pipa (x,y,z). Metal Loss ILI Tools (MFL, TFI, UT): mengukur kehilangan ketebalan dinding akibat korosi internal/eksternal atau gouge. Empat jenis Gel Pigs: Batching/separator gel, Debris pickup gel, Hydrocarbon gel, dan Dehydrating gel; kegunaan uniknya: mampu melewati perubahan diameter pipa, belokan tajam, dan pipa tanpa pig trap standar serta mengangkat debris tersuspensi",
     "—", "—", "Dok 5, Hal. 22–23 (Slide 43–46)"),
    (126, "Lima dari tujuh mekanisme kegagalan: (1) Korosi eksternal, (2) Korosi internal, (3) Kerusakan pihak ketiga (third-party damage), (4) Cacat material/konstruksi, (5) Gerakan tanah/geoteknik (pilihan lain: kesalahan operasi, SCC/fatigue). Perbedaan konsekuensi: Business consequences berdampak pada kerugian finansial/produksi/reputasi, sedangkan Safety consequences berdampak pada cedera/korban jiwa manusia dan kerusakan lingkungan parah",
     "—", "—", "Dok 5, Hal. 24 (Slide 47–48)"),
    (127, "Smooth Dent: penyok halus pada dinding pipa tanpa goresan tajam atau konsentrasi tegangan ekstrem; Kinked Dent: penyok dengan perubahan kelengkungan tajam yang menimbulkan konsentrasi tegangan tinggi; Gouge: goresan/gerusan mekanis yang mengurangi ketebalan dinding dan menciptakan pengerasan lokal rapuh; SCC (Stress Corrosion Cracking): retak koloni intergranular/transgranular akibat kombinasi tegangan tarik, lingkungan korosif, dan material rentan",
     "Kombinasi dent + gouge jauh lebih berbahaya daripada smooth dent murni dan umumnya memerlukan perbaikan struktural segera.",
     "—", "Dok 5, Hal. 25–26 (Slide 49–51)"),
    (128, "Tabel 2-3: Superficial → Grinding / coating repair; Moderate → Weld deposition / composite wrap / Type A sleeve; Severe → Full encirclement welded sleeve (Type B) / clamp bertekanan; Extreme → Cut-out dan penggantian segmen pipa (pipe replacement). Fungsi Hot-Tapping: membuat sambungan cabang atau bypass pada pipa yang masih bertekanan dan beroperasi tanpa shutdown total",
     "—", "—", "Dok 5, Hal. 26–28 (Slide 52–55)"),
    (129, "API 1160 (Managing System Integrity for Hazardous Liquid Pipelines); HCA (High-Consequence Areas)",
     "HCA meliputi wilayah padat penduduk, sumber air minum sensitif, area ekologis rentan, serta jalur perairan komersial yang berisiko fatal jika terjadi tumpahan pipa.",
     "—", "Dok 5, Hal. 28–29 (Slide 56–57)"),
    (130, "Lima elemen wajib Baseline Assessment Plan (U.S. DOT): (1) Identifikasi seluruh segmen pipa yang dapat memengaruhi HCA, (2) Pemilihan metode assessment yang sesuai (ILI, pressure test, direct assessment), (3) Jadwal pelaksanaan penilaian awal berdasarkan prioritas risiko, (4) Kriteria evaluasi dan jadwal remediasi anomali/cacat, (5) Dokumentasi teknis justifikasi metode dan interval penilaian ulang (re-assessment)",
     "—", "—", "Dok 5, Hal. 29–30 (Slide 58–60)"),

    # === DOKUMEN 6 (Q131 - Q152) ===
    (131, "(1) Isolating (isolasi/on-off aliran, misal perawatan pompa/perpipaan), (2) Non-return / NRV (mencegah aliran balik di outlet pompa), (3) Control (mengatur laju aliran/tekanan/level proses secara kontinu), (4) Safety Relief / SRV (melepas tekanan berlebih otomatis melindungi sistem dari overpressure)",
     "Pemilihan jenis katup wajib disesuaikan dengan fungsi utamanya agar tidak memicu erosi seat, kavitasi, atau kegagalan isolasi.",
     "—", "Dok 6, Hal. 1–4"),
    (132, "Nonreturn Valve / Check Valve (katup satu arah)",
     "Check valve bekerja otomatis memanfaatkan energi aliran fluida untuk membuka dan menutup saat aliran berhenti atau berbalik arah, melindungi impeller pompa dari putaran balik.",
     "—", "Dok 6, Hal. 4"),
    (133, "Pressure-Retaining Parts: (a) Body, (b) Bonnet, dan (d) Disc. Non-Pressure-Retaining Parts: (c) Stem Packing, (e) Yoke, dan (f) Back Seat",
     "Pressure-retaining parts menanggung langsung tekanan fluida proses sehingga kegagalannya berpotensi menimbulkan kebocoran besar atau pecah struktural.",
     "—", "Dok 6, Hal. 5"),
    (134, "Stem Packing: menyekat celah di sekeliling batang katup (stem) agar fluida bertekanan tidak bocor keluar ke lingkungan (external leakage). Back Seat: permukaan dudukan sekunder di dalam bonnet yang menyekat stem saat katup terbuka penuh sehingga memungkinkan penggantian/penyesuaian packing dalam kondisi darurat (mengurangi tekanan pada packing)",
     "—", "—", "Dok 6, Hal. 5"),
    (135, "Gate Valve: memiliki jalur aliran lurus sehingga pressure drop (ΔP) sangat rendah saat terbuka penuh, cocok untuk isolasi On/Off penuh tetapi TIDAK cocok untuk throttling (memicu getaran & erosi disc/seat). Globe Valve: jalur aliran berbelok (S-path) sehingga pressure drop (ΔP) lebih tinggi, namun sangat presisi dan ideal untuk fungsi throttling (pengaturan aliran)",
     "—", "—", "Dok 6, Hal. 6–7"),
    (136, "Ball Valve: gerak putar 90° (quarter-turn) memberikan respons buka-tutup sangat cepat (fast-acting) dan tight shut-off, namun saat dibuka sebagian kecepatan aliran tinggi mengikis soft seat/bola sehingga buruk untuk throttling presisi. Butterfly Valve: desain wafer/lug yang tipis, ringan, hemat ruang, dan ekonomis membuatnya sangat unggul untuk pipa berdiameter besar",
     "—", "—", "Dok 6, Hal. 8"),
    (137, "Tiga faktor penggerak Check Valve: (1) Perbedaan tekanan fluida (differential pressure / ΔP), (2) Gaya gravitasi (berat disc/swing), dan (3) Gaya pegas (spring-assisted closing)",
     "Penutupan cepat dibantu pegas (spring-loaded) mengurangi risiko water hammer dibandingkan swing check valve murni saat pompa berhenti mendadak.",
     "—", "Dok 6, Hal. 9"),
    (138, "Perbedaan Operator vs Actuator: (1) Sumber tenaga: Operator manual tenaga manusia (handwheel, lever, gear), Actuator tenaga eksternal otomatis; (2) Pengendalian: Operator lokal manual, Actuator jarak jauh/terintegrasi sistem kontrol (DCS/PLC); (3) Aplikasi: Operator untuk katup jarang dioperasikan/isolasi, Actuator untuk kontrol kontinu, ESD, atau lokasi sulit dijangkau. Tiga jenis actuator: Pneumatic, Electric, dan Hydraulic",
     "—", "—", "Dok 6, Hal. 10"),
    (139, "Cara kerja Spring-Return: saat daya/tekanan udara hilang, energi potensial pegas terkompresi dilepaskan untuk menggerakkan stem ke posisi aman otomatis. (a) Jalur cooling water reaktor → Fail-Open (agar pendinginan tetap mengalir mencegah overheating); (b) ESD jalur bahan bakar → Fail-Close (agar suplai bahan bakar terhenti total mencegah kebakaran/ledakan)",
     "Penentuan mode Fail-Safe (FO, FC, atau Fail-in-Place/lock-up) didasarkan pada analisis bahaya proses (HAZOP).",
     "—", "Dok 6, Hal. 11"),
    (140, "Urutan 6 blok: (1) Power Source / Control Signal → (2) Valve Actuator / Operator → (3) Valve Stem (transmisi gerak) → (4) Closure Element (Disc/Ball/Plug) → (5) Valve Seat & Body (sealing & aliran) → (6) Process Fluid (perubahan aliran/tekanan/level)",
     "Skematik ini membantu melokalisasi gangguan: apakah kegagalan berasal dari sinyal kontrol/suplai udara, aktuator, mekanisme stem, atau bagian internal katup.",
     "—", "Dok 6, Hal. 12"),
    (141, "Internal Leakage (passing): fluida tetap lolos melewati seat/disc saat katup dalam posisi tertutup penuh → dampak: kegagalan isolasi, kontaminasi produk, pemborosan energi/fluida. External Leakage: fluida keluar dari body/bonnet/stem packing ke atmosfer → dampak: bahaya keselamatan (kebakaran/beracun), pencemaran lingkungan, dan kehilangan inventori",
     "—", "—", "Dok 6, Hal. 13–14"),
    (142, "(a) Deposit/Fouling: penumpukan kerak/endapan fluida kotor → berdampak pada seat, disc, dan stem (katup macet/tidak rapat); (b) Erosion: hantaman fluida berkecepatan tinggi/partikel padat/throttling berlebih → mengikis seat, disc, dan trim; (c) Misadjustment: kalibrasi travel limit/positioner/packing tidak tepat → berdampak pada aktuator, stem, dan ketidakrapatan penutupan",
     "—", "—", "Dok 6, Hal. 15"),
    (143, "(a) Cavitation / flashing atau aliran turbulen akibat throttling berlebih / kerusakan trim; (b) Actuator/positioner hunting, ketidakstabilan sinyal kontrol, atau gesekan stem berlebih (stick-slip pada packing)",
     "Kavitasi menghasilkan suara seperti kerikil bergemerincing dan getaran tinggi yang cepat merusak permukaan trim/seat katup.",
     "Diagnosis gejala: Verifikasi ΔP, posisi bukaan, suplai udara instrumen, dan kalibrasi positioner.", "Dok 6, Hal. 16–17"),
    (144, "(1) Visual Inspection (senter, cermin, kamera endoskop/borescope), (2) Functional Test (pengoperasian manual/remote & indikator posisi), (3) Leakage Test (uji tekanan hidrostatis/pneumatik, soap bubble, acoustic/ultrasonic leak detector), (4) Stroke Test (stopwatch, valve diagnostic/positioner test kit)",
     "—", "—", "Dok 6, Hal. 18"),
    (145, "Enam dari delapan parameter: Pressure (P), Differential Pressure (ΔP), Flow rate, Temperature (T), Vibration/Noise, Valve Position (pilihan lain: Air supply pressure, Stroke time). Indikasi abnormal: ΔP naik tak wajar menandakan penyumbatan/katup tidak terbuka penuh (atau turun drastis saat seat tererosi); Stroke Time melambat menandakan gesekan stem/packing terlalu kencang, korosi, atau suplai udara/aktuator melemah",
     "—", "—", "Dok 6, Hal. 19"),
    (146, "(a) Kebocoran di sekitar stem packing → Kondisi: Packing aus/kendur (external leakage); Tindakan: Kencangkan gland follower secara bertahap atau ganti stem packing saat isolasi aman. (b) Aktuator tidak merespons perintah → Kondisi: Gangguan suplai daya/udara, kerusakan solenoid/positioner, atau stem macet; Tindakan: Periksa suplai energi/sinyal kontrol, uji aktuator terpisah, dan periksa kemacetan mekanis stem",
     "—", "—", "Dok 6, Hal. 20"),
    (147, "Reactive Maintenance hanya dapat diterima untuk katup non-kritis (tidak berdampak keselamatan, lingkungan, atau penghentian produksi) dengan biaya penggantian murah. Dua contoh Proactive Maintenance: (1) upgrade material seat/trim tahan erosi-korosi, (2) pemasangan filter/regulator udara instrumen atau modifikasi desain agar katup tidak dipaksa throttling di luar fungsinya",
     "—", "—", "Dok 6, Hal. 21–22"),
    (148, "Seat lapping (lapping permukaan seat dan disc)",
     "Lapping menggunakan pasta abrasif halus untuk mengembalikan kerataan kontak logam-ke-logam (metal-to-metal seating) sehingga kebocoran internal hilang tanpa harus mengganti body atau seat ring.",
     "—", "Dok 6, Hal. 23"),
    (149, "(a) Valve Body & Stem: setiap 6 bulan; (b) Packing, Actuator & Lubricant Point: setiap 3 bulan; (c) Seat & Disc: saat jadwal Overhaul / turnaround (atau berbasis hasil leakage test)",
     "Komponen bergerak dan penyekat dinamis (packing, aktuator, pelumasan) membutuhkan interval pemeliharaan lebih rapat dibanding bagian statis atau internal.",
     "—", "Dok 6, Hal. 24"),
    (150, "Diagnosis akhir: Internal Leakage (Valve Passing). Tiga kemungkinan akar penyebab: (1) Debris/kerak tersangkut di antara seat dan disc, (2) Kerusakan/keausan/erosi permukaan seat atau disc, (3) Actuator travel limit/stop salah setel (misadjustment) sehingga disc belum menutup 100% meski indikator menunjukkan Closed",
     "Indikator posisi yang menunjukkan 'Closed' tidak menjamin kerapatan fisik di dalam katup jika terjadi kerusakan seat atau kesalahan kalibrasi limit switch/travel stop.",
     "Diagnosis: Internal leakage (passing) pada gate valve isolasi.", "Dok 6, Hal. 25–26"),
    (151, "(a) Minor Seat Damage → Lakukan pembersihan dan seat lapping untuk memulihkan kerapatan; (b) Severe Seat Damage → Ganti komponen seat/disc (trim replacement) atau overhaul total; (c) Actuator Misadjustment → Kalibrasi ulang travel limit/stroke dan verifikasi posisi tutup penuh aktual",
     "—", "—", "Dok 6, Hal. 26"),
    (152, "Empat Post-Maintenance Testing: (1) Shell/body pressure test, (2) Seat leakage test, (3) Operational/functional & stroke test, (4) Kalibrasi indikator posisi/aktuator & pemeriksaan kebocoran packing. Dua standar internasional: API 598 (Valve Inspection and Testing) dan ISO 5208 (Industrial Valves — Pressure Testing)",
     "—", "—", "Dok 6, Hal. 26–28"),

    # === DOKUMEN 7 (Q153 - Q172) ===
    (153, "2,5 psig; Venting system (breather valve / PVRV / emergency vent)",
     "Karena pelat dinding dan atap AST sangat tipis terhadap tekanan internal maupun vakum, sistem venting yang andal mutlak untuk menyeimbangkan tekanan saat pengisian, pengosongan, dan perubahan suhu harian.",
     "—", "Dok 7, Hal. 1–2 (Slide 1–3)"),
    (154, "(a) Atap terlepas saat pengisian air: laju pengisian terlalu cepat sementara kapasitas/respons pressure relief vent tidak memadai (atau tersumbat) sehingga terjadi overpressure internal. (b) Dinding kolaps saat pengosongan: lubang vent tertutup lembaran plastik (kelalaian kerja) sehingga tekanan vakum di dalam tangki melebihi ketahanan tekuk (buckling) shell",
     "Kedua insiden nyata tersebut menegaskan bahwa AST sangat sensitif terhadap tekanan berlebih maupun vakum meski hanya beberapa inci kolom air.",
     "Diagnosis: Overpressure (kasus a) dan Vacuum collapse akibat vent tersumbat (kasus b).", "Dok 7, Hal. 2–3 (Slide 4–5)"),
    (155, "LPG sphere 2.000 m³ roboh: korosi parah tersembunyi pada kaki penyangga baja (support legs) di balik lapisan beton fireproofing sehingga gagal menahan beban penuh saat pengisian. Bejana vertikal pecah saat hydro-test: patah getas (brittle fracture) yang dipicu suhu air uji terlalu dingin (di bawah suhu transisi ulet-getas / MDMT material) disertai cacat las",
     "Pelajaran penting: inspeksi CUI/korosi di balik beton fireproofing wajib dilakukan berkala, dan temperatur air hydro-test harus selalu dikontrol di atas batas aman material.",
     "Diagnosis: Korosi tersembunyi kaki penyangga (sphere) dan Brittle fracture akibat air hydrotest terlalu dingin (bejana).", "Dok 7, Hal. 3–4 (Slide 6–7)"),
    (156, "(a) Nominal Capacity: kapasitas teoretis/nama desain tangki (berdasarkan dimensi standar); (b) Geometry Capacity: volume total ruang internal penuh tangki hingga puncak shell; (c) Storage Capacity: volume maksimum cairan yang aman diisi hingga batas High Liquid Level (HLL); (d) Net Working Capacity: volume cairan efektif yang dapat dipompa keluar-masuk, yaitu selisih antara HLL dan Low Liquid Level (LLL)",
     "Mengisi tangki melampaui HLL berisiko overfill, sedangkan mengosongkan di bawah LLL berisiko kavitasi pompa atau kandasnya floating roof.",
     "—", "Dok 7, Hal. 5 (Slide 9–10)"),
    (157, "Empat komponen struktural selain shell & bottom: Roof (atap), Rafter (rangka atap), Column (tiang penyangga internal), dan Top Angle / Curb Angle (pilihan lain: Anchor bolts, Wind girder, Nozzle/manway)",
     "—", "—", "Dok 7, Hal. 6 (Slide 11–12)"),
    (158, "Empat dari enam tipe atap: (1) Supported Cone Roof, (2) Self-Supporting Cone Roof, (3) Self-Supporting Dome/Umbrella Roof, (4) Cone/Dome Roof dengan Internal Floating Roof (IFR) (pilihan lain: External Floating Roof, Hanging Roof). Keunggulan IFR: menekan rugi penguapan (evaporation loss) dan emisi VOC secara drastis sekaligus melindungi dek apung dari hujan/angin",
     "—", "—", "Dok 7, Hal. 7 (Slide 13–14)"),
    (159, "(a) API Std 650: tangki las atmosferik (suhu ≤ 250°F, tekanan internal < 2,5 psig) vs API Std 620: tangki las besar bertekanan rendah (< 15 psig). (b) API Spec 12D: tangki field-welded kapasitas 500–10.000 bbl vs API Spec 12F: tangki shop-welded kapasitas 90–500 bbl",
     "—", "—", "Dok 7, Hal. 8–9 (Slide 15–17)"),
    (160, "(a) API 653 (Tank Inspection, Repair, Alteration, and Reconstruction); (b) API RP 576 (Inspection of Pressure-Relieving Devices); (c) API RP 579 / ASME FFS-1 (Fitness-for-Service)",
     "—", "—", "Dok 7, Hal. 8–9 (Slide 16 & 18)"),
    (161, "Lima risiko transfer: (1) Overfill/tumpahan, (2) Kontaminasi silang produk, (3) Overpressure/vakum, (4) Muatan listrik statis/kebakaran, (5) Kesalahan jalur/valve. Alasan pengendapan 6–24 jam: agar air bebas dan sedimen mengendap sempurna di dasar tangki sehingga pengukuran level air (water cut) dan pembuangan air (water draining) berlangsung akurat",
     "—", "—", "Dok 7, Hal. 10–11 (Slide 19–21)"),
    (162, "Total kerugian nilai minyak = $8.400 USD; Total tanah terkontaminasi = 9.000 ton",
     "Tabel 'Oil Loss by Drips and Drops' menunjukkan bahwa tetesan kecil yang diabaikan sepanjang tahun menimbulkan kerugian ekonomi dan biaya remediasi lingkungan yang masif.",
     "Langkah: 2 titik × 1.200 galon/th = 2.400 galon/th. Kerugian = 2.400 × $3,50 = $8.400 USD. Tanah tercemar = 2 × 4.500 ton = 9.000 ton.", "Dok 7, Hal. 11 (Slide 22)"),
    (163, "(a) Kesalahan operator: salah buka/tutup valve dan lalai memantau level saat pengisian (overfill); (b) Masalah perpipaan: korosi/bocor sambungan flange/gasket dan kegagalan fleksibilitas/pipa patah; (c) Kegagalan Secondary Containment: drain valve tanggul (bund) dibiarkan terbuka dan dinding tanggul retak/kapasitas tidak memadai",
     "—", "—", "Dok 7, Hal. 12–13 (Slide 23–26)"),
    (164, "Sacrificial Anode: periksa potensial proteksi, kontinuitas kabel, dan indikasi keausan/habisnya anoda. ICCP: periksa pembacaan tegangan & arus Transformer Rectifier secara berkala serta integritas anoda/kabel. Tiga kerusakan cat: pengelupasan (peeling/flaking), penggelembungan (blistering), dan karat/chalking/retak (cracking/rusting)",
     "—", "—", "Dok 7, Hal. 14 (Slide 27–28)"),
    (165, "Dilema Tank Cleaning: di satu sisi mahal (biaya pembersihan, pembuangan sludge B3, kehilangan kapasitas operasional/downtime), di sisi lain vital untuk mencegah korosi dasar tangki, menjaga kualitas produk, dan memungkinkan inspeksi internal (MFL/UT). Empat item pemeriksaan Facility Piping: kondisi penyangga pipa (supports), kebocoran flange/valve, kondisi lapisan cat/korosi eksternal, serta kondisi expansion joint/isolasi",
     "—", "—", "Dok 7, Hal. 15 (Slide 29–30)"),
    (166, "Empat kerusakan tipikal AST: (1) Penurunan fondasi/differential settlement (edge settlement/sinking), (2) Rongga di bawah dasar tangki (cavity under bottom), (3) Tekuk dinding (shell buckling) akibat angin/vakum/settlement, (4) Korosi bawah insulasi (CUI) atau kebocoran lap joint / akumulasi air hujan di floating roof",
     "—", "—", "Dok 7, Hal. 16–19 (Slide 31–38)"),
    (167, "Empat tahapan API 653: (1) Inspeksi (Inspection), (2) Evaluasi kelayakan (Evaluation / Suitability for Service), (3) Perbaikan/alterasi (Repair/Alteration), (4) Pengujian ulang & dokumentasi (Testing & Documentation). Empat beban evaluasi Shell: beban hidrostatis fluida, beban angin (wind load), beban gempa (seismic load), serta beban vakum internal",
     "—", "—", "Dok 7, Hal. 20–22 (Slide 39–44)"),
    (168, "Deteksi utama: kebocoran dan penipisan/korosi pelat dasar (terutama soil-side corrosion & pitting). Standar pendukung: API 651 (Cathodic Protection) dan API 652 (Lining of Aboveground Petroleum Storage Tank Bottoms). Empat opsi mitigasi: (1) perbaikan tambal/patch pelat lokal, (2) aplikasi internal lining (API 652), (3) pemasangan/upgrade proteksi katodik (API 651), (4) penggantian seluruh pelat dasar (bottom replacement)",
     "—", "—", "Dok 7, Hal. 23–25 (Slide 45–49)"),
    (169, "Spalling/retak beton pondasi wajib segera diperbaiki karena memungkinkan masuknya air ke tulangan baja (korosi tulangan) dan menciptakan celah/ketidakrataan tumpuan yang memicu konsentrasi tegangan pada pelat annular/shell. Dua hal diperiksa pada anchor bolts: kekencangan/integritas mur-baut dan tingkat korosi/distorsi batang baut",
     "—", "—", "Dok 7, Hal. 25 (Slide 50)"),
    (170, "Minimal setiap 5 tahun atau ¼ umur korosi shell. Untuk RL_shell = 16 tahun, inspeksi eksternal formal wajib dilakukan setiap 4 tahun",
     "Aturan API 653 memilih nilai terkecil antara 5 tahun dan seperempat sisa umur korosi dinding agar penipisan cepat tertangkap sebelum kritis.",
     "Rumus: T_eks = min(5 tahun; ¼ × RL_shell). Substitusi: ¼ × 16 = 4 tahun. Karena 4 < 5, maka T_eks = 4 tahun.", "Dok 7, Hal. 26 (Slide 51–52)"),
    (171, "Empat fase pemeliharaan tangki: (1) Preparation, (2) Out-of-Service Maintenance, (3) Box-up & Commissioning, (4) Routine In-Service Maintenance. Tujuh langkah Out-of-Service EEMUA 159: (1) Isolasi & pengosongan (emptying), (2) Gas-freeing & ventilasi, (3) Pembersihan (cleaning & sludge removal), (4) Inspeksi menyeluruh (NDT/MFL/UT), (5) Evaluasi & penentuan lingkup perbaikan, (6) Eksekusi perbaikan & pelapisan (repair/coating), (7) Pengujian (hydrotest/vacuum box) & pengembalian operasi",
     "—", "—", "Dok 7, Hal. 27–28 (Slide 53–56)"),
    (172, "Tiga komponen Indirect Costs: (1) Kehilangan kapasitas penyimpanan / lost opportunity produksi, (2) Biaya sewa tangki alternatif / logistik pengalihan produk, (3) Biaya manajemen proyek/pengawasan/administrasi selama downtime. Tiga strategi menekannya: (1) perencanaan matang & pre-fabrikasi sebelum shutdown, (2) inspeksi non-intrusif in-service (RBI/acoustic/robotic) untuk memperpanjang interval out-of-service, (3) percepatan durasi cleaning & koordinasi kontraktor terpadu",
     "—", "—", "Dok 7, Hal. 29–30 (Slide 57–59)"),

    # === DOKUMEN 8 (Q173 - Q188) ===
    (173, "(a) Beban dominan: AST = tekanan hidrostatis fluida; PV = tegangan membran akibat tekanan internal tinggi. (b) Kode desain: AST = API 650 (< 2,5 psig); PV = ASME BPVC Section VIII (> 15 psig). (c) Standar inspeksi: AST = API 653; PV = API 510. (d) Energi tersimpan: AST = rendah (fluida cair atmosferik); PV = sangat tinggi (gas/fluida bertekanan, risiko ledakan katastrofis)",
     "—", "—", "Dok 8, Hal. 1–3"),
    (174, "(a) Separator/Scrubber: memisahkan fasa gas, cairan hidrokarbon, dan air/tetesan (mist) dalam proses migas; (b) Steam Drum/Air Receiver: menampung uap/udara bertekanan sekaligus meredam fluktuasi tekanan dan memisahkan kondensat; (c) Pressurized Storage Sphere/Bullet: menyimpan gas cair bertekanan tinggi seperti LPG, propana, atau amonia secara aman",
     "—", "—", "Dok 8, Hal. 4"),
    (175, "Shell course makin tebal ke bawah karena tekanan hidrostatis cairan (P = ρ·g·h) meningkat linear terhadap kedalaman, sehingga tegangan keliling (hoop stress) terbesar berada di bagian dasar. Wind Girder: cincin pengaku melingkar untuk mencegah tekuk (buckling) dinding akibat beban angin. Bitumen Sand: bantalan pasir beraspal di bawah pelat dasar yang meratakan beban sekaligus menghambat kelembapan/korosi dari tanah",
     "—", "—", "Dok 8, Hal. 5–6"),
    (176, "Tiga bentuk Head PV: Ellipsoidal (umumnya 2:1), Torispherical (flanged & dished), dan Hemispherical (paling kuat untuk tekanan sangat tinggi). Penyangga PV Horizontal: Saddle supports; Penyangga PV Vertikal: Skirt support, Leg supports, atau Lug supports",
     "—", "—", "Dok 8, Hal. 7–10"),
    (177, "(a) Penurunan fondasi tidak merata pada PV: gejala awal = retak beton/baut angkur kendur/distorsi nozzle; dampak = tegangan lentur lokal berlebih pada shell dan sambungan pipa hingga retak/bocor bertekanan. (b) Korosi atap pada AST: gejala awal = karat/perforasi lubang kecil/genangan air; dampak = masuknya air hujan (kontaminasi produk), emisi uap berbahaya, hingga runtuhnya atap",
     "—", "—", "Dok 8, Hal. 11–12"),
    (178, "Lima jenis pemeriksaan API 510: (1) Internal Inspection, (2) External Inspection, (3) CUI Inspection, (4) Thickness Measurement, (5) On-Stream Inspection. Perbedaan ET vs PT: Eddy Current Testing (ET) menggunakan induksi elektromagnetik untuk mendeteksi cacat permukaan/dekat permukaan pada material konduktif tanpa perlu melepas coating tipis, sedangkan Liquid Penetrant Testing (PT) memakai cairan penetran kapiler hanya untuk cacat terbuka ke permukaan pada material non-berpori yang bersih dari cat",
     "—", "—", "Dok 8, Hal. 13–15"),
    (179, "Lima parameter kondisi abnormal API 510: (1) Ketebalan dinding di bawah batas t_min atau laju korosi melonjak tajam, (2) Adanya retak (cracks) pada lasan/shell/nozzle, (3) Pitting dalam yang melampaui kriteria izin, (4) Deformasi/blistering/bulging/distorsi mekanis, (5) Kebocoran pada flange/nozzle atau kerusakan insulasi/support parah",
     "—", "—", "Dok 8, Hal. 14 & 16"),
    (180, "(a) Shell & Head memakai PdM/CBM karena degradasi korosi/penipisan dapat dipantau progresif via UT/NDT sehingga perbaikan dijadwalkan tepat waktu; (b) PSV memakai PM berkala karena bersifat perangkat pengaman pasif (hidden failure) yang wajib diuji pop-test berkala agar pasti bekerja saat overpressure; (c) Coating/CP digolongkan Proactive karena menghilangkan/menghambat akar penyebab korosi elektrokimia sejak awal",
     "—", "—", "Dok 8, Hal. 17–18"),
    (181, "(a) Safety Valve (PSV, API 576): Metode = Bench pop-test / kalibrasi set pressure; Interval = 1–5 tahun (sesuai servis/risiko); Kriteria = set pressure dalam toleransi ±3% dan bebas bocor seat. (b) Pressure Gauge: Metode = Kalibrasi terhadap dead-weight tester / master gauge; Interval = 6–12 bulan; Kriteria = penyimpangan akurasi dalam batas ±1%",
     "—", "—", "Dok 8, Hal. 18"),
    (182, "Tiga kriteria penentuan CML menurut API 510 paragraf 5.6.3: (1) Lokasi dengan potensi laju korosi/erosi tertinggi (seperti zona inlet/impingement, dasar bejana, atau batas fasa cair-gas), (2) Area berkonsentrasi tegangan atau perubahan geometri/sambungan las (nozzle, head-to-shell), (3) Representasi merata di setiap komponen utama (shell courses, kedua head, dan nozzle kritis)",
     "—", "—", "Dok 8, Hal. 19–20"),
    (183, "t_min,shell = 5,85 mm",
     "Menggunakan rumus ketebalan dinding silinder tekanan internal berbasis jari-jari luar (OR) dari ASME BPVC Section VIII Division 1.",
     "Rumus: t_min,shell = (P · OR) / (S · E + 0,4 · P). Substitusi: P = 200 psi, OR = 400 mm, S = 16.000 psi, E = 0,85 → t_min,shell = (200 × 400) / (16.000 × 0,85 + 0,4 × 200) = 80.000 / (13.600 + 80) = 80.000 / 13.680 = 5,848 ≈ 5,85 mm.", "Dok 8, Hal. 21 & 33"),
    (184, "Faktor K = 1,0; t_min,head = 4,94 mm",
     "Untuk ellipsoidal head standar 2:1 (D/2h = 2,0), faktor geometri K bernilai tepat 1,0. Substitusi ke persamaan ASME Sec. VIII Div. 1 berbasis OD menghasilkan ketebalan minimum tutup ujung.",
     "Langkah 1: K = (1/6)[2 + (2,0)²] = (1/6)(6) = 1,0. Langkah 2: t_min,head = (P · OD · K) / [2·S·E + 2·P·(K - 0,1)] = (200 × 800 × 1,0) / [2(16.000)(1,0) + 2(200)(0,9)] = 160.000 / (32.000 + 360) = 160.000 / 32.360 = 4,944 ≈ 4,94 mm.", "Dok 8, Hal. 21"),
    (185, "CR konservatif = 0,125 mm/tahun; Remaining Life (RL) = 50,0 tahun; Interval inspeksi berikutnya = 10 tahun",
     "API 510 melarang penggunaan CR ≤ 0 untuk perhitungan umur sisa karena tidak aman; nilai konservatif 0,125 mm/th (5 mpy) digunakan. Interval inspeksi internal maksimum menurut API 510 adalah nilai terkecil antara ½ RL atau 10 tahun.",
     "Hitung RL = (t_actual - t_min) / CR = (9,50 - 3,25) / 0,125 = 6,25 / 0,125 = 50,0 tahun. Interval = min(½ × 50; 10) = min(25; 10) = 10 tahun.", "Dok 8, Hal. 21–22"),
    (186, "Kamera Thermography menangkap perbedaan profil temperatur permukaan dinding tangki secara non-intrusif: zona terbawah setinggi ±4 ft bersuhu jauh lebih dingin (101°F) dibanding zona fluida aktif di atasnya (127°F) karena endapan pasir bersifat isolator termal dan stagnan",
     "Keunggulan thermography adalah mampu mendeteksi level sedimen/sludge secara cepat saat tangki tetap beroperasi (on-stream) tanpa perlu pengosongan.",
     "Diagnosis: Akumulasi endapan pasir setinggi ±4 ft di dasar Surge Tank T-101.", "Dok 8, Hal. 24–26"),
    (187, "Rekomendasi PdM: inspeksi thermography berkala dan penjadwalan pengerukan/desanding berdasarkan ambang level pasir aktual. Alasan Proaktif Cone-Down Bottom: kemiringan kerucut ke bawah mengarahkan sedimen pasir secara gravitasi ke satu titik sumuran/drain pusat sehingga mudah dibilas keluar (mudah dikuras), tidak menumpuk merata seperti pada Flat Bottom",
     "—", "—", "Dok 8, Hal. 27–28"),
    (188, "Tindakan proaktif: Upgrade kelas material pompa API 610 dari S-5 (baja karbon/cast steel) ke S-6 (baja karbon dengan trim/impeller 12% Chrome). Unsur paduan yang ditingkatkan adalah Kromium (Cr sebesar 12%) untuk meningkatkan kekerasan dan ketahanan terhadap keausan abrasif-erosif partikel pasir",
     "—", "—", "Dok 8, Hal. 29–31"),

    # === DOKUMEN 9 (Q189 - Q200) ===
    (189, "Tiga alasan utama CP: (1) Ekonomi (menekan biaya perbaikan/penggantian aset dan downtime), (2) Keselamatan & keandalan operasional (mencegah pecah/bocor fasilitas kritis), (3) Perlindungan lingkungan (mencegah pencemaran tanah/air akibat kebocoran). Peran elektrokimia: struktur logam yang dilindungi dipaksa berperan sebagai KATODA (tempat reaksi reduksi) sehingga reaksi oksidasi/pelarutan logam (korosi) terhenti",
     "—", "—", "Dok 9, Hal. 1–3"),
    (190, "Tiga prinsip kerja CP: (1) Mengalirkan arus searah (DC) dari anoda melalui elektrolit menuju struktur logam, (2) Menjaga potensial struktur lebih negatif atau sama dengan -850 mV terhadap elektroda referensi Cu/CuSO₄ (E ≤ -850 mV vs CSE), (3) Bekerja sinergis dengan lapisan coating—CP secara khusus melindungi titik-titik cacat mikro/pori pada coating (coating holidays)",
     "Tanpa coating, kebutuhan arus CP untuk baja telanjang sangat besar; sebaliknya tanpa CP, korosi akan terkonsentrasi cepat pada coating holidays.",
     "Kriteria proteksi: E ≤ -850 mV vs Cu/CuSO₄.", "Dok 9, Hal. 3"),
    (191, "SACP (Sacrificial Anode CP): bekerja alami memanfaatkan beda potensial galvanik tanpa sumber listrik eksternal (self-powered), menggunakan anoda lebih aktif yang dikorbankan yaitu Magnesium (Mg), Seng (Zn), atau Aluminium (Al). ICCP (Impressed Current CP): menggunakan sumber daya DC eksternal (Transformer Rectifier) untuk memaksa arus mengalir dari anoda konsumsi sangat rendah yaitu MMO (Mixed Metal Oxide), HSCI (High Silicon Cast Iron), atau Grafit",
     "—", "—", "Dok 9, Hal. 4"),
    (192, "Tiga komponen utama ICCP: (1) Sumber Arus DC / Transformer Rectifier (mengubah AC menjadi DC terkontrol untuk mendorong aliran arus proteksi), (2) Anoda / Anode Bed (melepas arus ke elektrolit/tanah dan menanggung reaksi oksidasi), (3) Struktur yang dilindungi / Katoda (menerima arus proteksi dari elektrolit sehingga polarisasinya bergeser ke daerah imun korosi)",
     "Rangkaian lengkap membutuhkan elektrolit (tanah/air) serta kabel balik negatif dari struktur ke terminal negatif rectifier.",
     "—", "Dok 9, Hal. 4–5"),
    (193, "Empat faktor kesenjangan implementasi: (1) Distribusi arus tidak merata, (2) Kerusakan/degradasi lapisan coating, (3) Koneksi kabel/sambungan buruk atau putus, (4) Kurangnya pemantauan/kalibrasi berkala. Contoh aplikasi: Migas = pipa transmisi & anjungan lepas pantai (offshore); Maritim = lambung kapal & tiang pancang dermaga (jetty); Sipil/Penyimpanan = pelat dasar tangki (AST bottom) & baja tulangan beton bertulang",
     "—", "—", "Dok 9, Hal. 6–8"),
    (194, "Sistem terpilih: ICCP (Impressed Current Cathodic Protection). Dua kelebihan: (1) Kapasitas keluaran arus besar dan dapat diatur fleksibel untuk jalur sangat panjang (40 km) dengan umur anoda panjang, (2) Efektif pada resistivitas tanah sedang hingga tinggi. Dua kekurangan: (1) Memerlukan suplai listrik eksternal kontinu & perawatan rectifier rutin, (2) Risiko interferensi arus liar (stray current) serta overprotection jika penyetelan arus keliru",
     "SACP hanya ekonomis untuk struktur pendek/kecil, resistivitas rendah, atau area tanpa akses listrik.",
     "Kesimpulan: ICCP merupakan pilihan optimal untuk pipa transmisi 40 km.", "Dok 9, Hal. 9"),
    (195, "(1) Preventive Design: merancang kapasitas anoda, penempatan anode bed, isolasi flensa, dan kompatibilitas coating sejak fase desain agar korosi dicegah dari awal. (2) Routine Inspection pada Test Station: pengukuran berkala potensial pipe-to-soil terhadap elektroda referensi serta pemeriksaan kontinuitas kabel dan kondisi fisik kotak uji untuk memastikan proteksi tetap di bawah -850 mV",
     "—", "—", "Dok 9, Hal. 10"),
    (196, "ΔE = 125 mV → Pipa dinyatakan TERPROTEKSI MEMADAI",
     "Kriteria depolarisasi 100 mV (NACE SP0169) menyatakan struktur terproteksi cukup apabila pergeseran potensial antara kondisi instantaneous-off (bebas IR drop) dengan potensial terdepolarisasi setelah 24 jam minimal sebesar 100 mV.",
     "Rumus: ΔE = |E_off-i - E_off-24h|. Substitusi: ΔE = |-810 mV - (-685 mV)| = |-125 mV| = 125 mV. Karena 125 mV ≥ 100 mV → Terproteksi memadai.", "Dok 9, Hal. 11"),
    (197, "(1) Permanent Reference Electrode (elektroda referensi permanen yang ditanam dekat struktur), dan (2) Corrosion Coupon (kupon uji korosi yang terhubung ke sistem CP untuk mengukur laju korosi aktual serta potensial bebas IR drop)",
     "Keduanya memungkinkan pemantauan kondisi proteksi secara kontinu (PdM) tanpa harus menggali atau memutus seluruh jaringan rectifier.",
     "—", "Dok 9, Hal. 11"),
    (198, "Bahaya Stray Current: arus DC liar (misal dari rel kereta listrik) masuk ke pipa di satu lokasi dan keluar kembali ke tanah di lokasi lain menuju sumbernya; pada titik keluarnya arus (discharge point), pipa berubah menjadi ANODA sehingga mengalami korosi pitting sangat cepat hingga bocor. Tindakan proaktif lainnya: optimasi distribusi dan penempatan anoda menyesuaikan peta resistivitas tanah serta pemasangan drainage bond/isolating joint",
     "—", "—", "Dok 9, Hal. 12–13"),
    (199, "Tiga tindakan Corrective Maintenance CP: (1) Penggantian anoda yang telah habis/terdeplesi (anode replacement), (2) Perbaikan atau penyambungan ulang kabel/koneksi putus atau berkarat, (3) Perbaikan/penggantian modul Transformer Rectifier yang rusak (diode, fuse, trafo)",
     "—", "—", "Dok 9, Hal. 12–13"),
    (200, "Underprotection (arus kurang, E > -850 mV): laju korosi tidak terhenti sehingga logam tetap teroksidasi dan menipis. Overprotection (arus berlebih/terlalu negatif): memicu evolusi gas hidrogen di permukaan baja yang menyebabkan pelepasan coating (cathodic disbondment) dan penggetasan hidrogen (hydrogen embrittlement) pada baja berkekuatan tinggi. Empat variabel lingkungan/operasi: luas permukaan logam & kualitas coating, resistivitas tanah/air, kelembapan/kadar air, dan temperatur lingkungan",
     "Karena itu sistem CP modern dikelola sebagai Asset Lifecycle Management yang mengintegrasikan PM, PdM, dan Proactive agar potensial selalu berada di jendela aman.",
     "—", "Dok 9, Hal. 14–17"),
]

assert len(answers_101_200) == 100

doc_headers = {
    101: "Pembahasan Modul 4A (Lanjutan) — Piping & Pipeline Kel. 2 (Soal No. 101–106)",
    107: "Pembahasan Modul 4B — Piping & Pipeline Maintenance (Soal No. 107–130)",
    131: "Pembahasan Modul 5 — Valve & Valve Operator/Actuator (Soal No. 131–152)",
    153: "Pembahasan Modul 6A — Tank & Pressure Vessel Maintenance (Soal No. 153–172)",
    173: "Pembahasan Modul 6B — Atmospheric Tank & Pressure Vessels (Soal No. 173–188)",
    189: "Pembahasan Modul 7 — Cathodic Protection (Soal No. 189–200)",
}

blocks = []
for num, ans, exp, calc, ref in answers_101_200:
    if num in doc_headers:
        blocks.append(f'<h2 class="doc-title">{doc_headers[num]}</h2>')
    calc_html = f'<div class="ans-detail"><strong>Rumus / Perhitungan / Diagnosis:</strong> {calc}</div>' if calc != "—" else ""
    blocks.append(
        f'<div class="ans-item">'
        f'<div class="ans-head">No. {num} — Jawaban Akhir: {ans}</div>'
        f'<div class="ans-detail"><strong>Pembahasan Konsep:</strong> {exp}</div>'
        f'{calc_html}'
        f'<div class="ans-ref">Referensi Materi: {ref}</div>'
        f'</div>'
    )

html_part4 = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="eas_style.css">
<title>Tahap 3 — Kunci Jawaban &amp; Pembahasan (No. 101–200)</title>
</head>
<body>

<h1 class="stage-title">TAHAP 3 — KUNCI JAWABAN DAN PEMBAHASAN (SOAL NO. 101–200)</h1>
<h3 class="sub-title">B. Kunci Jawaban dan Pembahasan — Bagian 2 (Modul 4A s.d. Modul 7)</h3>

{''.join(blocks)}

</body>
</html>
"""

with open("eas_tmp_part_04.html", "w", encoding="utf-8") as f:
    f.write(html_part4)

html_to_pdf("eas_tmp_part_04.html", "eas_tmp_part_04.pdf")
r4 = PdfReader("eas_tmp_part_04.pdf")
print(f"Part 4 generated successfully: {len(r4.pages)} pages (Answers 101–200)")

