import ast
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def extract_var(filename: str, var_name: str):
    """Safely extract a literal Python variable from a generator script without executing side effects."""
    src = (BASE_DIR / filename).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=filename)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == var_name:
                    return ast.literal_eval(node.value)
    raise ValueError(f"Variable '{var_name}' not found in {filename}")


def detect_doc_id(src_text: str, q_num: int | None = None) -> int:
    if q_num is not None:
        if q_num <= 20:
            return 1
        if q_num <= 48:
            return 2
        if q_num <= 84:
            return 3
        if q_num <= 106:
            return 4
        if q_num <= 130:
            return 5
        if q_num <= 152:
            return 6
        if q_num <= 172:
            return 7
        if q_num <= 188:
            return 8
        return 9
    for i in range(1, 10):
        if f"Dok {i}" in src_text:
            return i
    return 1


DOC_META = {
    1: {"short": "Unbalance Mass", "full": "Dok 1 — Unbalance Mass", "pages": 15, "color": "#6366f1"},
    2: {"short": "Tribologi", "full": "Dok 2 — Tribologi", "pages": 27, "color": "#0ea5e9"},
    3: {"short": "Lubrication Mgmt", "full": "Dok 3 — Lubrication Management", "pages": 44, "color": "#10b981"},
    4: {"short": "Piping & Pipeline (K2)", "full": "Dok 4 — Piping & Pipeline (Kel. 2)", "pages": 28, "color": "#f59e0b"},
    5: {"short": "Pipeline Maintenance", "full": "Dok 5 — Piping & Pipeline Maintenance", "pages": 30, "color": "#ef4444"},
    6: {"short": "Valve & Actuator", "full": "Dok 6 — Valve & Operator/Actuator", "pages": 29, "color": "#8b5cf6"},
    7: {"short": "Tank & PV Maint", "full": "Dok 7 — Tank & PV Maintenance", "pages": 30, "color": "#ec4899"},
    8: {"short": "AST & Pressure Vessel", "full": "Dok 8 — Atmospheric Tank & PV", "pages": 33, "color": "#14b8a6"},
    9: {"short": "Cathodic Protection", "full": "Dok 9 — Cathodic Protection", "pages": 17, "color": "#f97316"},
}

CHEAT_FORMULAS = [
    {
        "cat": "Dok 1 — Unbalance Mass",
        "title": "Nilai Ketakseimbangan & Gaya Sentrifugal",
        "eqHtml": (
            '<div class="eq-row"><var>U</var> = <var>m</var> · <var>r</var> = <var>M</var> · <var>e</var> <span class="eq-unit">(gr·mm = kg·µm)</span></div>'
            '<div class="eq-row"><var>F</var> = <var>m</var> · <var>r</var> · <var>ω</var><sup>2</sup> <span class="eq-unit">(N)</span>, &nbsp; '
            '<var>ω</var> = <span class="mfrac"><span class="mnum">2<var>π</var><var>n</var></span><span class="mden">60</span></span></div>'
            '<div class="eq-row"><var>G</var> = <span class="mfrac"><span class="mnum"><var>e</var><sub>per</sub> · <var>ω</var></span><span class="mden">1000</span></span> <span class="eq-unit">(mm/s)</span></div>'
        ),
        "note": "Rasio L/D < 0,5 → 1-plane (Static); L/D > 2 → 2-plane (Dynamic)."
    },
    {
        "cat": "Dok 2 — Tribologi",
        "title": "Gesekan Kering, Kurva Stribeck & Aturan SKF",
        "eqHtml": (
            '<div class="eq-row"><var>μ</var> = <span class="mfrac"><span class="mnum"><var>F</var><sub>r</sub></span><span class="mden"><var>F</var><sub>n</sub></span></span>, &nbsp; '
            'Stribeck = <span class="mfrac"><span class="mnum"><var>η</var><var>N</var></span><span class="mden"><var>p</var><sub>av</sub></span></span> '
            'atau <span class="mfrac"><span class="mnum"><var>Z</var><var>N</var></span><span class="mden"><var>P</var></span></span></div>'
            '<div class="eq-row">Interval<sub>baru</sub> = Interval<sub>awal</sub> × (0,5)<sup>Δ<var>T</var> / 15°C</sup></div>'
        ),
        "note": "Aturan SKF: setiap kenaikan +15°C di atas 70°C → interval relubrikasi berkurang setengahnya (× 0,5)."
    },
    {
        "cat": "Dok 3 — Lubrication Mgmt",
        "title": "ISO 3448, ISO 4406, Kurva P–F, OEE & Umur Bearing",
        "eqHtml": (
            '<div class="eq-row">VG ± 10% <span class="eq-unit">(40°C)</span> &nbsp;|&nbsp; Δkode = +<var>n</var> → partikel × 2<sup><var>n</var></sup></div>'
            '<div class="eq-row"><var>T</var><sub>insp</sub> ≤ 0,5 · (P − F) &nbsp;|&nbsp; OEE = <var>A</var> × <var>P</var> × <var>Q</var></div>'
            '<div class="eq-row"><var>L</var><sub>h</sub> = <span class="mfrac"><span class="mnum">10<sup>6</sup></span><span class="mden">60<var>n</var></span></span> · '
            '<span class="mparen">(</span><span class="mfrac"><span class="mnum"><var>C</var></span><span class="mden"><var>P</var></span></span><span class="mparen">)</span><sup>3</sup></div>'
        ),
        "note": "MTBF = Uptime / Jml gagal; MTTR = Downtime / Jml gagal; +10°C di atas 65°C → laju oksidasi 2×."
    },
    {
        "cat": "Dok 4 & 5 — Piping & Pipeline",
        "title": "Corrosion Rate, Remaining Life & Uji Tekan",
        "eqHtml": (
            '<div class="eq-row">CR = <span class="mfrac"><span class="mnum"><var>t</var><sub>1</sub> − <var>t</var><sub>2</sub></span><span class="mden">Δ<var>t</var></span></span>, &nbsp; '
            'RL = <span class="mfrac"><span class="mnum"><var>t</var><sub>act</sub> − <var>t</var><sub>req</sub></span><span class="mden">CR</span></span></div>'
            '<div class="eq-row"><var>P</var><sub>test</sub> = (1,25 – 1,5) × <var>P</var><sub>desain</sub></div>'
        ),
        "note": "Belokan: Short Elbow 1D, Long Elbow 1,5D, Pipe Bend ≥ 3D. ROW 10–50 m, Safety Zone 30 m."
    },
    {
        "cat": "Dok 6 — Valve & Actuator",
        "title": "Operasi Rotari, Fail-Safe & Interval PM",
        "eqHtml": (
            '<div class="eq-row">Rotari: 0° (Open) – 90° (Closed)</div>'
            '<div class="eq-row">Fail-Open (Cooling) &nbsp;vs&nbsp; Fail-Close (ESD)</div>'
        ),
        "note": "Interval PM: Packing/Actuator/Pelumas 3 bln; Body/Stem 6 bln; Seat/Disc saat Overhaul."
    },
    {
        "cat": "Dok 7 & 8 — Tank & PV",
        "title": "ASME Sec. VIII Div. 1, API 510 & API 653",
        "eqHtml": (
            '<div class="eq-row"><var>t</var><sub>shell</sub> = <span class="mfrac"><span class="mnum"><var>P</var> · OR</span><span class="mden"><var>S</var><var>E</var> + 0,4<var>P</var></span></span></div>'
            '<div class="eq-row"><var>t</var><sub>head</sub> = <span class="mfrac"><span class="mnum"><var>P</var> · OD · <var>K</var></span><span class="mden">2<var>S</var><var>E</var> + 2<var>P</var>(<var>K</var> − 0,1)</span></span>, &nbsp; '
            '<var>K</var> = <span class="mfrac"><span class="mnum">1</span><span class="mden">6</span></span>[2 + (<span class="mfrac"><span class="mnum"><var>D</var></span><span class="mden">2<var>h</var></span></span>)<sup>2</sup>]</div>'
        ),
        "note": "AST DP < 2,5 psig (API 650). API 653 eks = min(5 th; ¼ RL_shell). API 510 int = min(10 th; ½ RL); CR < 0 → 0,125 mm/th."
    },
    {
        "cat": "Dok 9 — Cathodic Protection",
        "title": "Kriteria Proteksi & Depolarisasi 100 mV",
        "eqHtml": (
            '<div class="eq-row"><var>E</var> ≤ −850 mV <span class="eq-unit">vs Cu/CuSO<sub>4</sub></span></div>'
            '<div class="eq-row">Δ<var>E</var> = |<var>E</var><sub>off-i</sub> − <var>E</var><sub>off-24h</sub>| ≥ 100 mV</div>'
        ),
        "note": "SACP (Mg, Zn, Al) vs ICCP (Rectifier + MMO/HSCI/Grafit). Waspadai Stray Current & Overprotection."
    },
]


def build_dataset():
    coverage_map = []
    for i in range(1, 10):
        rows = extract_var("gen_part1.py", f"doc{i}")
        coverage_map.append({
            "docId": i,
            "docName": DOC_META[i]["full"],
            "shortName": DOC_META[i]["short"],
            "pages": DOC_META[i]["pages"],
            "color": DOC_META[i]["color"],
            "rows": [
                {
                    "page": r[0],
                    "topic": r[1],
                    "concept": r[2],
                    "formula": r[3],
                    "visual": r[4],
                    "count": r[5],
                }
                for r in rows
            ],
        })

    q_a = extract_var("gen_part2.py", "questions")
    ans_1 = extract_var("gen_part3.py", "answers_1_100")
    ans_2 = extract_var("gen_part4.py", "answers_101_200")
    ans_map = {a[0]: a for a in (ans_1 + ans_2)}
    assert len(q_a) == 200 and len(ans_map) == 200

    all_items = []
    for num, q_text, src in q_a:
        _, ans, exp, calc, ref = ans_map[num]
        doc_id = detect_doc_id(src, num)
        all_items.append({
            "id": f"A{num}",
            "code": f"No. {num}",
            "pack": "A",
            "packLabel": "Paket A (Utama)",
            "docId": doc_id,
            "docName": DOC_META[doc_id]["full"],
            "docShort": DOC_META[doc_id]["short"],
            "docColor": DOC_META[doc_id]["color"],
            "question": q_text,
            "source": src,
            "answer": ans,
            "explanation": exp,
            "calc": "" if calc == "—" else calc,
            "ref": ref,
        })

    extra_packs = [
        ("B", "Paket B (Paralel)", extract_var("gen_part5.py", "paket_b")),
        ("C", "Paket C (Prediksi EAS)", extract_var("gen_part5.py", "paket_c")),
        ("R", "Paket Remedial", extract_var("gen_part5.py", "paket_r")),
        ("P", "Paket Pengayaan", extract_var("gen_part5.py", "paket_p")),
    ]
    for pack_key, pack_label, rows in extra_packs:
        for code, q_text, src, ans, exp, calc in rows:
            doc_id = detect_doc_id(src, None)
            all_items.append({
                "id": code,
                "code": code,
                "pack": pack_key,
                "packLabel": pack_label,
                "docId": doc_id,
                "docName": DOC_META[doc_id]["full"],
                "docShort": DOC_META[doc_id]["short"],
                "docColor": DOC_META[doc_id]["color"],
                "question": q_text,
                "source": src,
                "answer": ans,
                "explanation": exp,
                "calc": "" if calc == "—" else calc,
                "ref": src,
            })

    assert len(all_items) == 280
    return all_items, coverage_map


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="id" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>TMP Study Studio — Bank Soal Interaktif EAS</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #f4f6fb;
  --bg-elev: #ffffff;
  --bg-subtle: #eef2f7;
  --bg-glass: rgba(255, 255, 255, 0.82);
  --text: #0f172a;
  --text-2: #475569;
  --text-3: #64748b;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --primary: #4f46e5;
  --primary-2: #06b6d4;
  --primary-soft: rgba(79, 70, 229, 0.10);
  --success: #10b981;
  --success-soft: rgba(16, 185, 129, 0.12);
  --warn: #f59e0b;
  --warn-soft: rgba(245, 158, 11, 0.13);
  --danger: #ef4444;
  --danger-soft: rgba(239, 68, 68, 0.12);
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.05);
  --shadow: 0 8px 24px -6px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 20px 40px -12px rgba(15, 23, 42, 0.14);
  --radius: 14px;
  --radius-sm: 10px;
  --sidebar-w: 264px;
}

[data-theme="dark"] {
  --bg: #090d16;
  --bg-elev: #111827;
  --bg-subtle: #182234;
  --bg-glass: rgba(17, 24, 39, 0.80);
  --text: #f8fafc;
  --text-2: #94a3b8;
  --text-3: #64748b;
  --border: #1e293b;
  --border-strong: #334155;
  --primary: #818cf8;
  --primary-2: #22d3ee;
  --primary-soft: rgba(129, 140, 248, 0.14);
  --success: #34d399;
  --success-soft: rgba(52, 211, 153, 0.14);
  --warn: #fbbf24;
  --warn-soft: rgba(251, 191, 36, 0.14);
  --danger: #f87171;
  --danger-soft: rgba(248, 113, 113, 0.14);
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.3);
  --shadow: 0 10px 28px -8px rgba(0, 0, 0, 0.45);
  --shadow-lg: 0 24px 48px -12px rgba(0, 0, 0, 0.65);
}

* { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
html, body { height: 100%; }
body {
  margin: 0;
  font-family: 'Plus Jakarta Sans', 'Segoe UI', system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.58;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}
body.no-scroll { overflow: hidden; }
button, .mod-card, .fc-flipper, summary { touch-action: manipulation; }

/* App Shell */
.app {
  display: flex;
  min-height: 100vh;
}

/* Sidebar */
.sidebar {
  width: var(--sidebar-w);
  background: var(--bg-elev);
  border-right: 1px solid var(--border);
  position: fixed;
  inset: 0 auto 0 0;
  display: flex;
  flex-direction: column;
  padding: 20px 14px;
  z-index: 60;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  transition: transform 0.25s cubic-bezier(.4,0,.2,1);
}
.sidebar-close {
  display: none;
  margin-left: auto;
  border: 1px solid var(--border);
  background: var(--bg-subtle);
  color: var(--text-2);
  width: 32px;
  height: 32px;
  border-radius: 8px;
  cursor: pointer;
  place-items: center;
  font-size: 0.95rem;
  flex-shrink: 0;
}
.logo {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 4px 10px 18px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 14px;
}
.logo-mark {
  width: 38px;
  height: 38px;
  border-radius: 11px;
  background: linear-gradient(135deg, #4f46e5, #06b6d4);
  display: grid;
  place-items: center;
  color: #fff;
  font-weight: 800;
  font-size: 0.95rem;
  box-shadow: 0 6px 16px rgba(79, 70, 229, 0.35);
  flex-shrink: 0;
}
.logo-text strong { display: block; font-size: 0.98rem; letter-spacing: -0.2px; }
.logo-text span { font-size: 0.72rem; color: var(--text-2); }

.nav-group-label {
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: var(--text-3);
  padding: 10px 12px 6px;
}
.nav-item {
  width: 100%;
  border: none;
  background: transparent;
  color: var(--text-2);
  padding: 10px 12px;
  border-radius: 10px;
  font-family: inherit;
  font-size: 0.88rem;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 11px;
  margin-bottom: 3px;
  transition: all 0.16s ease;
  text-align: left;
}
.nav-item svg { width: 18px; height: 18px; flex-shrink: 0; opacity: 0.85; }
.nav-item:hover { background: var(--bg-subtle); color: var(--text); }
.nav-item.active {
  background: var(--primary-soft);
  color: var(--primary);
}
.nav-item.active svg { opacity: 1; }
.nav-pill {
  margin-left: auto;
  font-size: 0.7rem;
  padding: 2px 7px;
  border-radius: 999px;
  background: var(--bg-subtle);
  color: var(--text-2);
  font-weight: 700;
}
.nav-item.active .nav-pill { background: var(--primary); color: #fff; }

/* XP Card in Sidebar */
.xp-card {
  margin-top: auto;
  background: linear-gradient(145deg, var(--primary-soft), rgba(6, 182, 212, 0.08));
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 13px;
}
.xp-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.xp-lvl { font-size: 0.78rem; font-weight: 800; color: var(--primary); }
.xp-pts { font-size: 0.75rem; font-weight: 700; color: var(--text-2); font-family: 'JetBrains Mono', monospace; }
.xp-title { font-size: 0.82rem; font-weight: 700; margin-bottom: 8px; }
.bar-track { height: 7px; background: var(--border); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; background: linear-gradient(90deg, #4f46e5, #06b6d4); border-radius: 999px; transition: width 0.35s ease; }

/* Main Content */
.main {
  flex: 1;
  margin-left: var(--sidebar-w);
  display: flex;
  flex-direction: column;
  min-width: 0;
}

/* Topbar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: var(--bg-glass);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border);
  padding: 12px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.topbar-left { display: flex; align-items: center; gap: 12px; min-width: 0; flex: 1; }
.menu-btn {
  display: none;
  border: 1px solid var(--border);
  background: var(--bg-elev);
  color: var(--text);
  width: 36px;
  height: 36px;
  border-radius: 9px;
  cursor: pointer;
  place-items: center;
  flex-shrink: 0;
}
.page-heading {
  font-size: 1.04rem;
  font-weight: 800;
  letter-spacing: -0.2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.topbar-right { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }

/* Buttons */
.btn {
  border: 1px solid var(--border);
  background: var(--bg-elev);
  color: var(--text);
  padding: 8px 14px;
  border-radius: 10px;
  font-family: inherit;
  font-size: 0.83rem;
  font-weight: 600;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  transition: all 0.16s ease;
}
.btn svg { width: 15px; height: 15px; }
.btn:hover { border-color: var(--border-strong); transform: translateY(-1px); box-shadow: var(--shadow-sm); }
.btn:active { transform: translateY(0); }
.btn-primary {
  background: linear-gradient(135deg, #4f46e5, #2563eb);
  color: #fff;
  border-color: transparent;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.28);
}
.btn-primary:hover { filter: brightness(1.07); color: #fff; }
.btn-success { background: var(--success-soft); color: var(--success); border-color: rgba(16,185,129,0.35); }
.btn-warn { background: var(--warn-soft); color: var(--warn); border-color: rgba(245,158,11,0.35); }
.btn-danger { background: var(--danger-soft); color: var(--danger); border-color: rgba(239,68,68,0.35); }
.btn-sm { padding: 6px 11px; font-size: 0.78rem; border-radius: 8px; }
.btn-icon { padding: 8px; width: 36px; height: 36px; justify-content: center; }

.pomo-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 6px 12px;
  border-radius: 999px;
  background: var(--bg-subtle);
  border: 1px solid var(--border);
  font-size: 0.8rem;
  font-weight: 700;
  font-family: 'JetBrains Mono', monospace;
  cursor: pointer;
  color: var(--text);
}
.pomo-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--text-3); }
.pomo-pill.running .pomo-dot { background: var(--success); box-shadow: 0 0 0 4px var(--success-soft); }

/* Content Wrapper */
.content {
  padding: 24px;
  max-width: 1120px;
  width: 100%;
  margin: 0 auto;
}
.view { display: none; animation: fadeIn 0.22s ease; }
.view.active { display: block; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }

/* Dashboard Hero */
.hero {
  background: linear-gradient(135deg, #312e81 0%, #1e40af 52%, #0e7490 100%);
  color: #fff;
  border-radius: 18px;
  padding: 26px 28px;
  margin-bottom: 22px;
  position: relative;
  overflow: hidden;
  box-shadow: var(--shadow-lg);
}
.hero::after {
  content: "";
  position: absolute;
  right: -60px;
  top: -60px;
  width: 240px;
  height: 240px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(34,211,238,0.32), transparent 70%);
  pointer-events: none;
}
.hero h2 { margin: 0 0 6px; font-size: 1.45rem; font-weight: 800; letter-spacing: -0.3px; }
.hero p { margin: 0 0 18px; opacity: 0.9; font-size: 0.92rem; max-width: 680px; }
.hero-actions { display: flex; gap: 10px; flex-wrap: wrap; }
.hero .btn-white { background: #fff; color: #1e293b; border: none; font-weight: 700; }
.hero .btn-glass { background: rgba(255,255,255,0.16); color: #fff; border: 1px solid rgba(255,255,255,0.28); }

/* KPI Grid */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin-bottom: 22px;
}
.kpi-card {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 16px 18px;
  box-shadow: var(--shadow-sm);
}
.kpi-label { font-size: 0.74rem; font-weight: 700; color: var(--text-2); text-transform: uppercase; letter-spacing: 0.5px; }
.kpi-val { font-size: 1.55rem; font-weight: 800; margin: 4px 0 2px; letter-spacing: -0.5px; }
.kpi-sub { font-size: 0.76rem; color: var(--text-3); }

/* Module Mastery Grid */
.section-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.section-head h3 { margin: 0; font-size: 1rem; font-weight: 800; }
.mod-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}
.mod-card {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 16px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 10px;
  transition: transform 0.16s ease, border-color 0.16s ease;
  cursor: pointer;
}
.mod-card:hover { transform: translateY(-2px); border-color: var(--primary); }
.mod-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
.mod-dot { width: 10px; height: 10px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
.mod-name { font-weight: 700; font-size: 0.92rem; flex: 1; }
.mod-pct { font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; font-weight: 700; color: var(--primary); }
.mod-foot { display: flex; justify-content: space-between; font-size: 0.76rem; color: var(--text-2); }

/* Filter Bar */
.filter-panel {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 14px;
  margin-bottom: 16px;
  box-shadow: var(--shadow-sm);
  display: grid;
  grid-template-columns: 2.2fr 1.2fr 1.4fr 1.1fr;
  gap: 10px;
}
input[type="text"], select, textarea {
  width: 100%;
  padding: 9px 12px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: var(--bg-subtle);
  color: var(--text);
  font-family: inherit;
  font-size: 0.86rem;
  outline: none;
  transition: border-color 0.15s, box-shadow 0.15s;
}
input[type="text"]:focus, select:focus, textarea:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-soft);
}

/* Question Cards */
.q-card {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 18px 20px;
  margin-bottom: 14px;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.18s ease, box-shadow 0.18s ease;
}
.q-card:hover { box-shadow: var(--shadow); }
.q-card.mastered { border-left: 4px solid var(--success); }
.q-card.bookmarked { border-right: 4px solid var(--warn); }
.q-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 10px;
}
.tags { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
.tag {
  font-size: 0.72rem;
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--primary-soft);
  color: var(--primary);
}
.tag-neutral { background: var(--bg-subtle); color: var(--text-2); border: 1px solid var(--border); }
.tag-ok { background: var(--success-soft); color: var(--success); }
.tag-bm { background: var(--warn-soft); color: var(--warn); }

.q-body { font-size: 0.98rem; font-weight: 500; margin-bottom: 6px; overflow-wrap: break-word; }
.q-ref { font-size: 0.77rem; color: var(--text-3); margin-bottom: 12px; overflow-wrap: break-word; }
.scratch { min-height: 46px; resize: vertical; margin-bottom: 12px; }
.q-actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
.practice-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 12px;
}
.practice-bar-actions { display: flex; gap: 8px; }

.ans-panel {
  margin-top: 14px;
  padding: 15px 16px;
  border-radius: 12px;
  background: var(--bg-subtle);
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  display: none;
  animation: fadeIn 0.2s ease;
  overflow-wrap: break-word;
}
.ans-panel.open { display: block; }
.ans-final { font-size: 0.94rem; font-weight: 800; color: var(--primary); margin-bottom: 8px; }
.ans-exp { font-size: 0.89rem; color: var(--text); }
.ans-calc {
  margin-top: 10px;
  padding: 11px 13px;
  border-radius: 10px;
  background: var(--primary-soft);
  border: 1px solid rgba(129, 140, 248, 0.22);
  font-size: 0.85rem;
  line-height: 1.65;
  overflow-x: auto;
  overflow-wrap: break-word;
}
.calc-title {
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: var(--primary);
  margin-bottom: 6px;
}
.calc-steps {
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.calc-step {
  font-family: 'Plus Jakarta Sans', 'Segoe UI', system-ui, sans-serif;
  color: var(--text);
}
.calc-badge {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 800;
  color: var(--primary);
  background: var(--bg-elev);
  border: 1px solid var(--border);
  padding: 1px 7px;
  border-radius: 6px;
  margin-right: 6px;
}

/* Mathematical Typography */
sub, sup {
  font-size: 0.72em;
  line-height: 0;
  position: relative;
  vertical-align: baseline;
}
sub { bottom: -0.25em; }
sup { top: -0.45em; }
.fx-card .fx-eq var, .eq-row var {
  font-style: italic;
  font-family: 'Cambria Math', 'STIX Two Math', Georgia, 'Times New Roman', serif;
  font-weight: 600;
}
.mfrac {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  margin: 0 3px;
  font-size: 0.92em;
  line-height: 1.15;
}
.mfrac > .mnum {
  border-bottom: 1.4px solid currentColor;
  padding: 0 4px 2px;
  text-align: center;
}
.mfrac > .mden {
  padding: 2px 4px 0;
  text-align: center;
}
.mparen {
  font-size: 1.65em;
  font-weight: 300;
  vertical-align: middle;
  line-height: 1;
}
.eq-row {
  padding: 4px 0;
  line-height: 1.75;
}
.eq-row + .eq-row {
  border-top: 1px dashed rgba(129, 140, 248, 0.25);
  margin-top: 4px;
  padding-top: 6px;
}
.eq-unit {
  font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--text-2);
  font-style: normal;
}

/* 3D Flashcard Stage */
.fc-stage { max-width: 760px; margin: 0 auto; }
.fc-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}
.fc-filters { display: flex; gap: 8px; flex-wrap: wrap; }
.fc-filters select { width: auto; }
.fc-meta { display: flex; gap: 8px; align-items: center; }
.fc-scene {
  perspective: 1200px;
  margin-bottom: 16px;
}
.fc-flipper {
  position: relative;
  min-height: 360px;
  transform-style: preserve-3d;
  transition: transform 0.55s cubic-bezier(.22,1,.36,1);
  cursor: pointer;
}
.fc-flipper.flipped { transform: rotateY(180deg); }
.fc-face {
  position: absolute;
  inset: 0;
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden;
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 28px;
  box-shadow: var(--shadow-lg);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow-y: auto;
}
.fc-back {
  transform: rotateY(180deg);
  border-color: var(--primary);
  background: linear-gradient(180deg, var(--bg-elev) 0%, var(--bg-subtle) 100%);
}
.fc-q-text { font-size: 1.15rem; font-weight: 600; line-height: 1.6; margin: 18px 0; }
.fc-hint { font-size: 0.78rem; color: var(--text-3); text-align: center; }
.fc-rate-bar {
  display: flex;
  justify-content: center;
  gap: 10px;
  flex-wrap: wrap;
  margin-bottom: 12px;
}

/* Quiz */
.quiz-card {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 24px;
  box-shadow: var(--shadow);
}
.quiz-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  padding-bottom: 14px;
  margin-bottom: 16px;
  border-bottom: 1px solid var(--border);
}
.timer-badge {
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.1rem;
  font-weight: 800;
  padding: 6px 14px;
  border-radius: 999px;
  background: var(--warn-soft);
  color: var(--warn);
}
.score-hero {
  background: linear-gradient(135deg, rgba(16,185,129,0.16), rgba(79,70,229,0.16));
  border: 1px solid var(--success);
  border-radius: 14px;
  padding: 18px 20px;
  margin-bottom: 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

/* Coverage Map */
details.acc {
  background: var(--bg-elev);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  margin-bottom: 12px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
}
details.acc summary {
  padding: 14px 18px;
  font-weight: 700;
  cursor: pointer;
  list-style: none;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
details.acc[open] summary { border-bottom: 1px solid var(--border); background: var(--bg-subtle); }
.tbl-wrap { overflow-x: auto; padding: 12px; }
table.modern-tbl { width: 100%; border-collapse: collapse; font-size: 0.83rem; }
table.modern-tbl th, table.modern-tbl td {
  padding: 8px 10px;
  border-bottom: 1px solid var(--border);
  text-align: left;
  vertical-align: top;
}
table.modern-tbl th { font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.4px; color: var(--text-2); }
code.fx {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.78rem;
  background: var(--primary-soft);
  color: var(--primary);
  padding: 2px 6px;
  border-radius: 6px;
  display: inline-block;
  max-width: 100%;
  overflow-wrap: break-word;
  word-break: break-word;
}
.map-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}
.map-search { max-width: 320px; }

/* Formula Drawer Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(2, 6, 23, 0.65);
  backdrop-filter: blur(5px);
  z-index: 100;
  display: none;
  justify-content: flex-end;
}
.modal-backdrop.open { display: flex; }
.drawer {
  width: min(460px, 94vw);
  height: 100%;
  background: var(--bg-elev);
  border-left: 1px solid var(--border);
  padding: 22px;
  overflow-y: auto;
  animation: slideIn 0.22s ease;
}
@keyframes slideIn { from { transform: translateX(30px); opacity: 0; } to { transform: translateX(0); opacity: 1; } }
.fx-card {
  background: var(--bg-subtle);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 13px 14px;
  margin-bottom: 10px;
}
.fx-card h4 { margin: 0 0 6px; font-size: 0.88rem; }
.fx-card .fx-eq {
  font-family: 'Cambria Math', 'STIX Two Math', Georgia, 'Times New Roman', serif;
  font-size: 0.96rem;
  color: var(--text);
  background: var(--primary-soft);
  border: 1px solid rgba(129, 140, 248, 0.22);
  padding: 9px 12px;
  border-radius: 10px;
  margin-bottom: 8px;
  overflow-x: auto;
  overflow-wrap: break-word;
}
.fx-card p { margin: 0; font-size: 0.8rem; color: var(--text-2); }

/* Toast */
.toast-wrap {
  position: fixed;
  right: 20px;
  bottom: 20px;
  z-index: 120;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.toast {
  background: var(--bg-elev);
  border: 1px solid var(--primary);
  color: var(--text);
  padding: 10px 16px;
  border-radius: 12px;
  font-size: 0.84rem;
  font-weight: 700;
  box-shadow: var(--shadow-lg);
  animation: fadeIn 0.2s ease;
}

.pagination { display: flex; justify-content: center; gap: 6px; flex-wrap: wrap; margin-top: 18px; }

/* Mobile Bottom Navigation Bar */
.mobile-nav {
  display: none;
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 50;
  background: var(--bg-glass);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-top: 1px solid var(--border);
  padding: 6px 6px calc(6px + env(safe-area-inset-bottom));
  grid-template-columns: repeat(5, 1fr);
  gap: 2px;
}
.m-nav-item {
  border: none;
  background: transparent;
  color: var(--text-3);
  font-family: inherit;
  font-size: 0.66rem;
  font-weight: 700;
  padding: 6px 2px 4px;
  border-radius: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  cursor: pointer;
  transition: color 0.15s ease, background 0.15s ease;
}
.m-nav-item svg { width: 20px; height: 20px; }
.m-nav-item.active {
  color: var(--primary);
  background: var(--primary-soft);
}

/* Mobile Overlay */
.sidebar-overlay {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(2,6,23,0.55);
  z-index: 55;
  backdrop-filter: blur(2px);
}
@media (max-width: 960px) {
  .sidebar { transform: translateX(-100%); width: min(290px, 84vw); }
  .sidebar.open { transform: translateX(0); box-shadow: var(--shadow-lg); }
  .sidebar-close { display: grid; }
  .sidebar-overlay.open { display: block; }
  .main { margin-left: 0; }
  .menu-btn { display: grid; }
  .kpi-grid { grid-template-columns: repeat(2, 1fr); }
  .mod-grid { grid-template-columns: repeat(2, 1fr); }
  .filter-panel { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 768px) {
  .mobile-nav { display: grid; }
  .content { padding: 16px 14px calc(84px + env(safe-area-inset-bottom)); }
  input[type="text"], select, textarea { font-size: 16px; padding: 10px 12px; }
  .fc-kb-hint { display: none; }
  .toast-wrap {
    right: 12px;
    left: 12px;
    bottom: calc(74px + env(safe-area-inset-bottom));
    align-items: center;
  }
  .toast { max-width: 100%; text-align: center; }
}
@media (max-width: 680px) {
  /* Responsive Coverage Map: Stacked Cards instead of squished table */
  .map-search { max-width: 100%; width: 100%; }
  details.acc summary { padding: 12px 14px; gap: 8px; flex-wrap: wrap; font-size: 0.88rem; }
  .tbl-wrap { padding: 10px; overflow-x: visible; }
  table.modern-tbl, table.modern-tbl tbody, table.modern-tbl tr, table.modern-tbl td {
    display: block;
    width: 100%;
  }
  table.modern-tbl thead { display: none; }
  table.modern-tbl tr {
    background: var(--bg-subtle);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px 12px;
    margin-bottom: 10px;
  }
  table.modern-tbl tr:last-child { margin-bottom: 0; }
  table.modern-tbl td {
    border-bottom: 1px dashed var(--border);
    padding: 6px 0;
    font-size: 0.84rem;
  }
  table.modern-tbl td:last-child { border-bottom: none; padding-bottom: 2px; }
  table.modern-tbl td::before {
    content: attr(data-label);
    display: block;
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    color: var(--text-3);
    margin-bottom: 2px;
  }
}
@media (max-width: 600px) {
  .topbar { padding: 10px 12px; gap: 8px; }
  .topbar-left { gap: 9px; }
  .page-heading { font-size: 0.94rem; }
  .topbar-right { gap: 6px; }
  .pomo-pill { padding: 6px 10px; font-size: 0.76rem; gap: 6px; }
  .pomo-label { display: none; }
  .hide-xs { display: none; }
  .btn-icon { width: 34px; height: 34px; padding: 6px; }
  #btnQuickFx { padding: 6px 10px; }

  /* Dashboard */
  .hero { padding: 18px 16px; border-radius: 14px; margin-bottom: 16px; }
  .hero h2 { font-size: 1.18rem; line-height: 1.3; }
  .hero p { font-size: 0.84rem; margin-bottom: 14px; }
  .hero-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .hero-actions .btn { justify-content: center; padding: 10px 10px; font-size: 0.8rem; }
  .hero-actions .btn-white { grid-column: 1 / -1; padding: 11px 14px; font-size: 0.86rem; }

  .kpi-grid { gap: 10px; margin-bottom: 16px; }
  .kpi-card { padding: 12px 13px; border-radius: 12px; }
  .kpi-label { font-size: 0.66rem; }
  .kpi-val { font-size: 1.28rem; }
  .kpi-sub { font-size: 0.72rem; }

  .section-head h3 { font-size: 0.9rem; line-height: 1.35; }
  .mod-grid { grid-template-columns: 1fr; gap: 10px; }
  .mod-card { padding: 14px; }

  /* Bank Soal */
  .filter-panel { grid-template-columns: 1fr; padding: 12px; gap: 8px; margin-bottom: 12px; }
  .practice-bar { flex-direction: column; align-items: stretch; gap: 8px; }
  .practice-bar-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .practice-bar-actions .btn { justify-content: center; min-height: 38px; }

  .q-card { padding: 14px; margin-bottom: 12px; border-radius: 12px; }
  .q-body { font-size: 0.93rem; }
  .q-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .q-actions .btn { justify-content: center; min-height: 40px; padding: 8px 10px; }
  .q-actions .btn-ans { grid-column: 1 / -1; }
  .ans-panel { padding: 12px 13px; }
  .ans-final { font-size: 0.9rem; }
  .ans-exp { font-size: 0.85rem; }
  .ans-calc { font-size: 0.76rem; padding: 9px 10px; }

  /* Flashcard */
  .fc-toolbar { flex-direction: column; align-items: stretch; gap: 8px; }
  .fc-filters { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .fc-filters select { width: 100%; }
  .fc-filters select:last-child { grid-column: 1 / -1; }
  .fc-meta { justify-content: space-between; }
  .fc-flipper { min-height: 410px; }
  .fc-face { padding: 18px 16px; border-radius: 16px; }
  .fc-q-text { font-size: 1rem; line-height: 1.55; margin: 12px 0; }
  .fc-rate-bar {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
  }
  .fc-rate-bar .btn { justify-content: center; min-height: 42px; padding: 8px 10px; font-size: 0.8rem; }
  #btnFcMaster { grid-column: 1 / -1; order: 1; }
  #btnFcAgain { order: 2; }
  #btnFcBookmark { order: 3; }
  #btnFcPrev { order: 4; }
  #btnFcNext { order: 5; }

  /* Quiz */
  .quiz-card { padding: 16px 14px; border-radius: 14px; }
  #btnStartQuiz { width: 100%; justify-content: center; min-height: 44px; }
  .quiz-top { flex-direction: column; align-items: stretch; gap: 10px; }
  .quiz-top-actions { display: flex; align-items: center; justify-content: space-between; gap: 8px; width: 100%; }
  .quiz-top-actions .btn-primary { flex: 1; justify-content: center; min-height: 40px; }
  .timer-badge { font-size: 0.96rem; padding: 6px 12px; }
  .score-hero { padding: 14px; }
  .quiz-grade-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; width: 100%; }
  .quiz-grade-label { grid-column: 1 / -1; }
  .quiz-grade-row .btn { justify-content: center; min-height: 38px; padding: 6px 6px; font-size: 0.76rem; }

  /* Drawer & Pagination */
  .drawer { width: 100vw; padding: 16px; border-left: none; }
  .pagination { gap: 5px; }
  .pagination .btn { min-width: 36px; min-height: 36px; justify-content: center; padding: 6px 9px; }
}
</style>
</head>
<body>

<div class="sidebar-overlay" id="sidebarOverlay"></div>

<div class="app">
  <!-- SIDEBAR -->
  <aside class="sidebar" id="sidebar">
    <div class="logo">
      <div class="logo-mark">TMP</div>
      <div class="logo-text">
        <strong>TMP Study Studio</strong>
        <span>EAS Teknik Mesin • FT-IRS</span>
      </div>
      <button class="sidebar-close" id="btnCloseSidebar" aria-label="Tutup Menu">✕</button>
    </div>

    <div class="nav-group-label">Menu Belajar</div>
    <button class="nav-item active" data-view="dashboard">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="9" rx="2"/><rect x="14" y="3" width="7" height="5" rx="2"/><rect x="14" y="12" width="7" height="9" rx="2"/><rect x="3" y="16" width="7" height="5" rx="2"/></svg>
      Dashboard
    </button>
    <button class="nav-item" data-view="practice">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
      Bank Soal
      <span class="nav-pill">280</span>
    </button>
    <button class="nav-item" data-view="flashcard">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>
      Flashcard 3D
    </button>
    <button class="nav-item" data-view="quiz">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
      Simulasi Ujian
    </button>
    <button class="nav-item" data-view="map">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"/><line x1="8" y1="2" x2="8" y2="18"/><line x1="16" y1="6" x2="16" y2="22"/></svg>
      Peta Materi
      <span class="nav-pill">9 Dok</span>
    </button>

    <div class="nav-group-label">Alat Bantu</div>
    <button class="nav-item" id="btnOpenFormulas">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 4H6l6 8-6 8h12"/></svg>
      Rumus Cepat (Cheat Sheet)
    </button>
    <button class="nav-item" id="btnResetAll">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"/></svg>
      Reset Progres
    </button>

    <div class="xp-card">
      <div class="xp-top">
        <span class="xp-lvl" id="xpLevel">LV. 1</span>
        <span class="xp-pts" id="xpPts">0 XP</span>
      </div>
      <div class="xp-title" id="xpRank">Junior Maintenance Tech</div>
      <div class="bar-track"><div class="bar-fill" id="xpBar" style="width:0%"></div></div>
    </div>
  </aside>

  <!-- MAIN WORKSPACE -->
  <div class="main">
    <header class="topbar">
      <div class="topbar-left">
        <button class="menu-btn" id="btnMenu" aria-label="Menu">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
        </button>
        <div class="page-heading" id="topHeading">Dashboard Belajar</div>
      </div>
      <div class="topbar-right">
        <button class="pomo-pill" id="btnPomo" title="Klik untuk Mulai/Jeda Pomodoro 25 menit (Klik kanan untuk reset)">
          <span class="pomo-dot"></span>
          <span id="pomoText"><span class="pomo-label">Fokus </span><span id="pomoTime">25:00</span></span>
        </button>
        <button class="btn btn-sm" id="btnQuickFx" title="Rumus Cepat">ƒx<span class="hide-xs"> Rumus</span></button>
        <button class="btn btn-icon" id="btnTheme" title="Ganti Tema Terang/Gelap">☀️</button>
      </div>
    </header>

    <main class="content">
      <!-- VIEW 1: DASHBOARD -->
      <section id="view-dashboard" class="view active">
        <div class="hero">
          <h2>Siap Taklukkan EAS Teknik &amp; Manajemen Perawatan?</h2>
          <p>280 soal unik beserta pembahasan rinci dari seluruh 9 dokumen (253 halaman). Lacak penguasaan per modul, latih ingatan dengan Flashcard 3D, dan uji kecepatanmu di Simulasi Ujian.</p>
          <div class="hero-actions">
            <button class="btn btn-white" onclick="switchView('practice')">Mulai Latihan Soal →</button>
            <button class="btn btn-glass" onclick="switchView('flashcard')">Main Flashcard 3D</button>
            <button class="btn btn-glass" onclick="switchView('quiz')">Simulasi Ujian EAS</button>
          </div>
        </div>

        <div class="kpi-grid">
          <div class="kpi-card">
            <div class="kpi-label">Penguasaan Total</div>
            <div class="kpi-val" id="dashMastered" style="color:var(--success)">0%</div>
            <div class="kpi-sub" id="dashMasteredSub">0 dari 280 soal dikuasai</div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Bookmark Review</div>
            <div class="kpi-val" id="dashBookmark" style="color:var(--warn)">0</div>
            <div class="kpi-sub">Soal ditandai untuk diulang</div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Total XP Belajar</div>
            <div class="kpi-val" id="dashXP" style="color:var(--primary)">0 XP</div>
            <div class="kpi-sub" id="dashRankSub">Junior Maintenance Tech</div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Cakupan Materi</div>
            <div class="kpi-val">9 Dok</div>
            <div class="kpi-sub">253 halaman terverifikasi 100%</div>
          </div>
        </div>

        <div class="section-head">
          <h3>Progres Penguasaan per Dokumen (Klik Modul untuk Langsung Latihan)</h3>
        </div>
        <div class="mod-grid" id="moduleGrid"></div>
      </section>

      <!-- VIEW 2: PRACTICE LIST -->
      <section id="view-practice" class="view">
        <div class="filter-panel">
          <input type="text" id="searchInput" placeholder="Cari soal, rumus, kode standar (mis: ISO 4406, ASME, API 510, Stribeck)...">
          <select id="packFilter">
            <option value="ALL">Semua Paket (280)</option>
            <option value="A">Paket A — Utama (200)</option>
            <option value="B">Paket B — Paralel (25)</option>
            <option value="C">Paket C — Prediksi EAS (20)</option>
            <option value="R">Paket Remedial (15)</option>
            <option value="P">Paket Pengayaan HOTS (20)</option>
          </select>
          <select id="docFilter">
            <option value="ALL">Semua Dokumen (1–9)</option>
            <option value="1">Dok 1 — Unbalance Mass</option>
            <option value="2">Dok 2 — Tribologi</option>
            <option value="3">Dok 3 — Lubrication Mgmt</option>
            <option value="4">Dok 4 — Piping &amp; Pipeline (K2)</option>
            <option value="5">Dok 5 — Pipeline Maintenance</option>
            <option value="6">Dok 6 — Valve &amp; Actuator</option>
            <option value="7">Dok 7 — Tank &amp; PV Maint</option>
            <option value="8">Dok 8 — AST &amp; Pressure Vessel</option>
            <option value="9">Dok 9 — Cathodic Protection</option>
          </select>
          <select id="statusFilter">
            <option value="ALL">Semua Status</option>
            <option value="UNMASTERED">Belum Dikuasai</option>
            <option value="MASTERED">Sudah Dikuasai</option>
            <option value="BOOKMARKED">Ditandai (Bookmark)</option>
          </select>
        </div>

        <div class="practice-bar">
          <div id="listInfo" style="font-size:0.84rem; color:var(--text-2); font-weight:600;"></div>
          <div class="practice-bar-actions">
            <button class="btn btn-sm" id="btnExpandAll">Buka Semua Kunci</button>
            <button class="btn btn-sm" id="btnCollapseAll">Tutup Semua Kunci</button>
          </div>
        </div>

        <div id="questionList"></div>
        <div class="pagination" id="pagination"></div>
      </section>

      <!-- VIEW 3: 3D FLASHCARD -->
      <section id="view-flashcard" class="view">
        <div class="fc-stage">
          <div class="fc-toolbar">
            <div class="fc-filters">
              <select id="fcPack">
                <option value="ALL">Semua Paket</option>
                <option value="A">Paket A</option>
                <option value="B">Paket B</option>
                <option value="C">Paket C</option>
                <option value="R">Remedial</option>
                <option value="P">Pengayaan</option>
              </select>
              <select id="fcDoc">
                <option value="ALL">Semua Dokumen</option>
                <option value="1">Dok 1 — Unbalance</option>
                <option value="2">Dok 2 — Tribologi</option>
                <option value="3">Dok 3 — Lubrication</option>
                <option value="4">Dok 4 — Piping K2</option>
                <option value="5">Dok 5 — Pipeline Maint</option>
                <option value="6">Dok 6 — Valve</option>
                <option value="7">Dok 7 — Tank Maint</option>
                <option value="8">Dok 8 — AST &amp; PV</option>
                <option value="9">Dok 9 — Cathodic</option>
              </select>
              <select id="fcFilter">
                <option value="UNMASTERED">Belum Dikuasai</option>
                <option value="ALL">Semua Kartu</option>
                <option value="BOOKMARKED">Bookmark Saja</option>
              </select>
            </div>
            <div class="fc-meta">
              <span id="fcCounter" style="font-family:'JetBrains Mono',monospace; font-size:0.85rem; font-weight:700; color:var(--text-2);">0 / 0</span>
              <button class="btn btn-sm" id="btnFcShuffle">🔀 Acak</button>
            </div>
          </div>

          <div class="fc-scene">
            <div class="fc-flipper" id="fcFlipper">
              <div class="fc-face fc-front">
                <div>
                  <div class="tags" id="fcFrontTags"></div>
                  <div class="fc-q-text" id="fcQText">Memuat kartu...</div>
                </div>
                <div>
                  <div class="q-ref" id="fcQRef" style="margin-bottom:8px;"></div>
                  <div class="fc-hint">Ketuk kartu untuk membalik &amp; melihat jawaban</div>
                </div>
              </div>
              <div class="fc-face fc-back">
                <div>
                  <div class="tags" style="margin-bottom:12px;">
                    <span class="tag">KUNCI JAWABAN &amp; PEMBAHASAN</span>
                  </div>
                  <div class="ans-final" id="fcAnsFinal"></div>
                  <div class="ans-exp" id="fcAnsExp"></div>
                  <div class="ans-calc" id="fcAnsCalc" style="display:none;"></div>
                </div>
                <div class="fc-hint">Klik kartu untuk kembali ke soal • Beri penilaian di bawah</div>
              </div>
            </div>
          </div>

          <div class="fc-rate-bar">
            <button class="btn" id="btnFcPrev">← Prev</button>
            <button class="btn btn-danger" id="btnFcAgain">✗ Ulangi Lagi</button>
            <button class="btn btn-warn" id="btnFcBookmark">★ Bookmark (B)</button>
            <button class="btn btn-success" id="btnFcMaster">✓ Paham! +10 XP (M)</button>
            <button class="btn" id="btnFcNext">Next →</button>
          </div>
          <div class="fc-hint fc-kb-hint">Shortcut: <b>Space</b> Balik • <b>← / →</b> Navigasi • <b>M</b> Paham • <b>B</b> Bookmark</div>
        </div>
      </section>

      <!-- VIEW 4: QUIZ SIMULATION -->
      <section id="view-quiz" class="view">
        <div id="quizSetup" class="quiz-card">
          <h2 style="margin:0 0 6px; font-size:1.25rem;">Simulasi Ujian EAS (Koreksi Mandiri)</h2>
          <p style="margin:0 0 18px; color:var(--text-2); font-size:0.9rem;">Pilih paket soal dan durasi ujian. Kerjakan dengan serius, lalu koreksi jawabanmu secara mandiri untuk mendapatkan nilai akhir &amp; +50 XP.</p>
          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px,1fr)); gap:12px; margin-bottom:18px;">
            <div>
              <label style="display:block; font-size:0.78rem; font-weight:700; color:var(--text-2); margin-bottom:6px;">Paket Ujian</label>
              <select id="quizSource">
                <option value="C">Paket C — Prediksi EAS (20 Soal)</option>
                <option value="B">Paket B — Paralel Setara EAS (25 Soal)</option>
                <option value="R">Paket Remedial — Konsep Dasar (15 Soal)</option>
                <option value="P">Paket Pengayaan — HOTS (20 Soal)</option>
                <option value="RAND15">Sprint Acak 15 Soal (Semua Dokumen)</option>
                <option value="RAND25">Simulasi Acak 25 Soal (Semua Dokumen)</option>
              </select>
            </div>
            <div>
              <label style="display:block; font-size:0.78rem; font-weight:700; color:var(--text-2); margin-bottom:6px;">Durasi Waktu</label>
              <select id="quizDuration">
                <option value="20">20 Menit (Sprint)</option>
                <option value="45" selected>45 Menit (Standar)</option>
                <option value="60">60 Menit</option>
                <option value="90">90 Menit (Full EAS)</option>
              </select>
            </div>
          </div>
          <button class="btn btn-primary" id="btnStartQuiz">▶ Mulai Simulasi Sekarang</button>
        </div>

        <div id="quizActive" class="quiz-card" style="display:none;">
          <div class="quiz-top">
            <div>
              <div id="quizTitle" style="font-size:1.05rem; font-weight:800;">Simulasi Ujian</div>
              <div id="quizSub" style="font-size:0.8rem; color:var(--text-2);"></div>
            </div>
            <div class="quiz-top-actions" style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
              <span class="timer-badge" id="quizTimer">45:00</span>
              <button class="btn btn-primary" id="btnFinishQuiz">✓ Selesai &amp; Koreksi</button>
              <button class="btn btn-sm" id="btnCancelQuiz">Keluar</button>
            </div>
          </div>
          <div id="quizScoreHero" style="display:none;" class="score-hero"></div>
          <div id="quizQuestions"></div>
        </div>
      </section>

      <!-- VIEW 5: COVERAGE MAP -->
      <section id="view-map" class="view">
        <div class="map-header">
          <div style="font-size:0.88rem; color:var(--text-2);">Peta ringkasan 9 dokumen (253 halaman) lengkap dengan rumus &amp; konsep penting.</div>
          <input type="text" id="mapSearch" class="map-search" placeholder="Filter topik, rumus, atau standar...">
        </div>
        <div id="coverageContainer"></div>
      </section>
    </main>
  </div>
</div>

<!-- MOBILE BOTTOM NAVIGATION -->
<nav class="mobile-nav" aria-label="Navigasi Mobile">
  <button class="m-nav-item active" data-view="dashboard">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="9" rx="2"/><rect x="14" y="3" width="7" height="5" rx="2"/><rect x="14" y="12" width="7" height="9" rx="2"/><rect x="3" y="16" width="7" height="5" rx="2"/></svg>
    <span>Home</span>
  </button>
  <button class="m-nav-item" data-view="practice">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
    <span>Soal</span>
  </button>
  <button class="m-nav-item" data-view="flashcard">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>
    <span>Kartu</span>
  </button>
  <button class="m-nav-item" data-view="quiz">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
    <span>Ujian</span>
  </button>
  <button class="m-nav-item" data-view="map">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"/><line x1="8" y1="2" x2="8" y2="18"/><line x1="16" y1="6" x2="16" y2="22"/></svg>
    <span>Materi</span>
  </button>
</nav>

<!-- FORMULA CHEAT SHEET DRAWER -->
<div class="modal-backdrop" id="fxBackdrop">
  <div class="drawer">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
      <h3 style="margin:0; font-size:1.08rem;">ƒx Rumus &amp; Kriteria Kunci EAS</h3>
      <button class="btn btn-sm" id="btnCloseFx">Tutup ✕</button>
    </div>
    <div id="fxList"></div>
  </div>
</div>

<div class="toast-wrap" id="toastWrap"></div>

<script>
const ITEMS = __ITEMS_JSON__;
const COVERAGE_MAP = __COVERAGE_JSON__;
const CHEAT_FORMULAS = __FORMULAS_JSON__;

const STORAGE_KEY = "tmp_study_studio_v2";
let state = {
  mastered: {},
  bookmarked: {},
  notes: {},
  xp: 0,
  theme: "dark"
};

try {
  const s = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
  state = {
    mastered: s.mastered || {},
    bookmarked: s.bookmarked || {},
    notes: s.notes || {},
    xp: s.xp || 0,
    theme: s.theme || "dark"
  };
} catch (e) {}

const RANKS = [
  { min: 0, title: "Junior Maintenance Tech" },
  { min: 150, title: "Field Inspector" },
  { min: 400, title: "Reliability Analyst" },
  { min: 800, title: "Maintenance Planner" },
  { min: 1400, title: "Senior Reliability Engineer" },
  { min: 2200, title: "Master of TMP" }
];

function getRank(xp) {
  let lv = 1, title = RANKS[0].title, next = RANKS[1].min, prev = 0;
  for (let i = 0; i < RANKS.length; i++) {
    if (xp >= RANKS[i].min) {
      lv = i + 1;
      title = RANKS[i].title;
      prev = RANKS[i].min;
      next = RANKS[i + 1] ? RANKS[i + 1].min : RANKS[i].min + 1000;
    }
  }
  const pct = Math.min(100, Math.round(((xp - prev) / (next - prev)) * 100));
  return { lv, title, pct };
}

function toast(msg) {
  const wrap = document.getElementById("toastWrap");
  const el = document.createElement("div");
  el.className = "toast";
  el.textContent = msg;
  wrap.appendChild(el);
  setTimeout(() => { el.style.opacity = "0"; setTimeout(() => el.remove(), 220); }, 2400);
}

function addXP(pts, reason) {
  state.xp = Math.max(0, (state.xp || 0) + pts);
  saveState();
  if (reason) toast(`+${pts} XP • ${reason}`);
}

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  updateGlobalUI();
}

function applyTheme() {
  document.documentElement.setAttribute("data-theme", state.theme);
  document.getElementById("btnTheme").textContent = state.theme === "dark" ? "☀️" : "🌙";
}
applyTheme();

document.getElementById("btnTheme").addEventListener("click", () => {
  state.theme = state.theme === "dark" ? "light" : "dark";
  applyTheme();
  saveState();
});

document.getElementById("btnResetAll").addEventListener("click", () => {
  if (confirm("Reset semua progres belajar, XP, bookmark, dan catatan?")) {
    state.mastered = {};
    state.bookmarked = {};
    state.notes = {};
    state.xp = 0;
    saveState();
    renderDashboard();
    renderList();
    buildFcDeck();
    toast("Progres belajar telah direset.");
  }
});

// Mobile sidebar toggle
const sidebar = document.getElementById("sidebar");
const overlay = document.getElementById("sidebarOverlay");
function openSidebar() {
  sidebar.classList.add("open");
  overlay.classList.add("open");
  document.body.classList.add("no-scroll");
}
function closeSidebar() {
  sidebar.classList.remove("open");
  overlay.classList.remove("open");
  if (!fxBackdrop.classList.contains("open")) document.body.classList.remove("no-scroll");
}
document.getElementById("btnMenu").addEventListener("click", () => {
  if (sidebar.classList.contains("open")) closeSidebar();
  else openSidebar();
});
document.getElementById("btnCloseSidebar").addEventListener("click", closeSidebar);
overlay.addEventListener("click", closeSidebar);

// Navigation
const VIEW_TITLES = {
  dashboard: "Dashboard Belajar",
  practice: "Bank Soal & Pembahasan",
  flashcard: "Flashcard 3D Interaktif",
  quiz: "Simulasi Ujian EAS",
  map: "Peta Materi & Rumus (9 Dokumen)"
};

window.switchView = function(viewName) {
  document.querySelectorAll(".nav-item[data-view], .m-nav-item[data-view]").forEach(b => b.classList.toggle("active", b.dataset.view === viewName));
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + viewName));
  document.getElementById("topHeading").textContent = VIEW_TITLES[viewName] || "TMP Study Studio";
  closeSidebar();
  if (viewName === "dashboard") renderDashboard();
  if (viewName === "practice") renderList(true);
  if (viewName === "flashcard") buildFcDeck();
  window.scrollTo({ top: 0, behavior: "smooth" });
};

document.querySelectorAll(".nav-item[data-view], .m-nav-item[data-view]").forEach(btn => {
  btn.addEventListener("click", () => switchView(btn.dataset.view));
});

// Pomodoro Focus Timer
let pomoSec = 25 * 60;
let pomoInt = null;
const btnPomo = document.getElementById("btnPomo");
const pomoTime = document.getElementById("pomoTime");
function renderPomo() {
  const m = String(Math.floor(pomoSec / 60)).padStart(2, "0");
  const s = String(pomoSec % 60).padStart(2, "0");
  pomoTime.textContent = `${m}:${s}`;
}
btnPomo.addEventListener("click", () => {
  if (pomoInt) {
    clearInterval(pomoInt);
    pomoInt = null;
    btnPomo.classList.remove("running");
  } else {
    btnPomo.classList.add("running");
    pomoInt = setInterval(() => {
      pomoSec--;
      renderPomo();
      if (pomoSec <= 0) {
        clearInterval(pomoInt);
        pomoInt = null;
        btnPomo.classList.remove("running");
        pomoSec = 25 * 60;
        renderPomo();
        addXP(30, "Sesi Pomodoro 25 menit selesai!");
      }
    }, 1000);
  }
});
btnPomo.addEventListener("contextmenu", (e) => {
  e.preventDefault();
  clearInterval(pomoInt);
  pomoInt = null;
  btnPomo.classList.remove("running");
  pomoSec = 25 * 60;
  renderPomo();
  toast("Timer Pomodoro direset ke 25:00");
});

// Formula Drawer
const fxBackdrop = document.getElementById("fxBackdrop");
function openFx() {
  fxBackdrop.classList.add("open");
  closeSidebar();
  document.body.classList.add("no-scroll");
}
function closeFx() {
  fxBackdrop.classList.remove("open");
  document.body.classList.remove("no-scroll");
}
document.getElementById("btnOpenFormulas").addEventListener("click", openFx);
document.getElementById("btnQuickFx").addEventListener("click", openFx);
document.getElementById("btnCloseFx").addEventListener("click", closeFx);
fxBackdrop.addEventListener("click", (e) => { if (e.target === fxBackdrop) closeFx(); });

function esc(s) {
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}

function fmtMath(s) {
  let t = esc(s);
  // Multi-part compound subscripts
  t = t
    .replace(/\bE_off-24h\b/g, "E<sub>off-24h</sub>")
    .replace(/\bE_off-i\b/g, "E<sub>off-i</sub>")
    .replace(/\bt_min,shell\b/g, "t<sub>min,shell</sub>")
    .replace(/\bt_min,head\b/g, "t<sub>min,head</sub>");
  // General variable subscripts (e.g. e_per, F_r, t_act, RL_shell, Δt_next, μ_k)
  t = t.replace(/([A-Za-zμΔωη]+)_([A-Za-z0-9]+)/g, "$1<sub>$2</sub>");
  // Superscripts with ^(...) or ^x
  t = t.replace(/\^\(([^)]+)\)/g, "<sup>$1</sup>");
  t = t.replace(/\^([A-Za-z0-9−\-]+)/g, "<sup>$1</sup>");
  // Clean spacing around subtraction between subscripted terms & true minus sign
  t = t.replace(/<\/sub>\s*-\s*([A-Za-z0-9(])/g, "</sub> − $1");
  t = t.replace(/([tF])₁-([tF])₂/g, "$1<sub>1</sub> − $2<sub>2</sub>");
  t = t.replace(/(\b[A-Za-z0-9)\]]+)\s-\s([A-Za-z0-9(\[−\-])/g, "$1 − $2");
  t = t.replace(/([≤≥=|(])\s*-(\d)/g, "$1−$2");
  t = t.replace(/\(K-0,1\)/g, "(K − 0,1)");
  t = t.replace(/CuSO₄/g, "CuSO<sub>4</sub>");
  t = t.replace(/([A-Za-z])₁/g, "$1<sub>1</sub>").replace(/([A-Za-z])₂/g, "$1<sub>2</sub>");
  return t;
}

function fmtCalc(s) {
  if (!s) return "";
  const labelRe = /(?:^|\.\s+|\s)(Rumus:|Konversi(?:\s+hari)?:|Substitusi:|Hitung(?:\s*\([a-z0-9]+\))?:|Langkah(?:\s+\d+)?:|Kesimpulan:|Diagnosis(?:\s+awal|\s+akhir|\s+gejala)?:|Kriteria proteksi:|Evaluasi:)/g;
  const parts = [];
  let lastIdx = 0;
  let match;
  let currentLabel = null;
  while ((match = labelRe.exec(s)) !== null) {
    const chunk = s.slice(lastIdx, match.index).trim().replace(/\.$/, "");
    if (chunk) parts.push({ label: currentLabel, body: chunk });
    currentLabel = match[1].replace(/:$/, "");
    lastIdx = labelRe.lastIndex;
  }
  const tail = s.slice(lastIdx).trim();
  if (tail) parts.push({ label: currentLabel, body: tail });

  if (parts.length <= 1 && !parts[0]?.label) {
    return `<div class="calc-title">Perhitungan / Diagnosis</div><div class="calc-step">${fmtMath(s)}</div>`;
  }
  return `<div class="calc-title">Perhitungan / Diagnosis</div><div class="calc-steps">` +
    parts.map(p => `<div class="calc-step">${p.label ? `<span class="calc-badge">${esc(p.label)}</span>` : ""}${fmtMath(p.body)}</div>`).join("") +
    `</div>`;
}

document.getElementById("fxList").innerHTML = CHEAT_FORMULAS.map(f => `
  <div class="fx-card">
    <div style="font-size:0.7rem; font-weight:700; color:var(--text-3); text-transform:uppercase; margin-bottom:2px;">${esc(f.cat)}</div>
    <h4>${esc(f.title)}</h4>
    <div class="fx-eq">${f.eqHtml}</div>
    <p>${fmtMath(f.note)}</p>
  </div>
`).join("");

function updateGlobalUI() {
  const mCount = Object.keys(state.mastered).filter(k => state.mastered[k]).length;
  const bCount = Object.keys(state.bookmarked).filter(k => state.bookmarked[k]).length;
  const pct = Math.round((mCount / ITEMS.length) * 100);
  const rank = getRank(state.xp || 0);

  document.getElementById("xpLevel").textContent = `LV. ${rank.lv}`;
  document.getElementById("xpPts").textContent = `${state.xp || 0} XP`;
  document.getElementById("xpRank").textContent = rank.title;
  document.getElementById("xpBar").style.width = `${rank.pct}%`;

  document.getElementById("dashMastered").textContent = `${pct}%`;
  document.getElementById("dashMasteredSub").textContent = `${mCount} dari ${ITEMS.length} soal dikuasai`;
  document.getElementById("dashBookmark").textContent = `${bCount}`;
  document.getElementById("dashXP").textContent = `${state.xp || 0} XP`;
  document.getElementById("dashRankSub").textContent = rank.title;
}

// === DASHBOARD ===
function renderDashboard() {
  updateGlobalUI();
  const grid = document.getElementById("moduleGrid");
  grid.innerHTML = COVERAGE_MAP.map(doc => {
    const docItems = ITEMS.filter(it => it.docId === doc.docId);
    const done = docItems.filter(it => state.mastered[it.id]).length;
    const pct = Math.round((done / docItems.length) * 100);
    return `
      <div class="mod-card" onclick="openDocPractice(${doc.docId})">
        <div class="mod-top">
          <span class="mod-dot" style="background:${doc.color}"></span>
          <div class="mod-name">${esc(doc.docName)}</div>
          <span class="mod-pct">${pct}%</span>
        </div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${pct}%; background:${doc.color}"></div>
        </div>
        <div class="mod-foot">
          <span>${done} / ${docItems.length} soal dikuasai</span>
          <span>${doc.pages} hal →</span>
        </div>
      </div>
    `;
  }).join("");
}

window.openDocPractice = function(docId) {
  document.getElementById("packFilter").value = "ALL";
  document.getElementById("docFilter").value = String(docId);
  document.getElementById("statusFilter").value = "ALL";
  document.getElementById("searchInput").value = "";
  switchView("practice");
  renderList(false);
};

// === PRACTICE MODE ===
let currentPage = 1;
const PAGE_SIZE = 20;

function getFiltered() {
  const q = document.getElementById("searchInput").value.trim().toLowerCase();
  const pack = document.getElementById("packFilter").value;
  const doc = document.getElementById("docFilter").value;
  const st = document.getElementById("statusFilter").value;
  return ITEMS.filter(it => {
    if (pack !== "ALL" && it.pack !== pack) return false;
    if (doc !== "ALL" && String(it.docId) !== doc) return false;
    if (st === "MASTERED" && !state.mastered[it.id]) return false;
    if (st === "UNMASTERED" && state.mastered[it.id]) return false;
    if (st === "BOOKMARKED" && !state.bookmarked[it.id]) return false;
    if (q) {
      const hay = (it.code + " " + it.question + " " + it.answer + " " + it.explanation + " " + it.calc + " " + it.source).toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
}

function renderList(keepPage = false) {
  const filtered = getFiltered();
  if (!keepPage) currentPage = 1;
  const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  if (currentPage > totalPages) currentPage = totalPages;

  const start = (currentPage - 1) * PAGE_SIZE;
  const slice = filtered.slice(start, start + PAGE_SIZE);

  document.getElementById("listInfo").textContent = filtered.length
    ? `Menampilkan ${start + 1}–${start + slice.length} dari ${filtered.length} soal (Hal. ${currentPage}/${totalPages})`
    : "Tidak ada soal yang cocok dengan filter.";

  const wrap = document.getElementById("questionList");
  wrap.innerHTML = slice.map(it => {
    const isM = !!state.mastered[it.id];
    const isB = !!state.bookmarked[it.id];
    const note = state.notes[it.id] || "";
    return `
      <div class="q-card ${isM ? "mastered" : ""} ${isB ? "bookmarked" : ""}" data-id="${it.id}">
        <div class="q-header">
          <div class="tags">
            <span class="tag">${esc(it.code)}</span>
            <span class="tag tag-neutral">${esc(it.packLabel)}</span>
            <span class="tag tag-neutral" style="border-left:3px solid ${it.docColor}">${esc(it.docShort)}</span>
            ${isM ? '<span class="tag tag-ok">✓ Dikuasai</span>' : ''}
            ${isB ? '<span class="tag tag-bm">★ Bookmark</span>' : ''}
          </div>
        </div>
        <div class="q-body">${fmtMath(it.question)}</div>
        <div class="q-ref">Sumber: ${esc(it.source)}</div>
        <textarea class="scratch" placeholder="Tulis jawabanmu dulu di sini sebelum intip kunci (opsional)...">${esc(note)}</textarea>
        <div class="q-actions">
          <button class="btn btn-primary btn-sm btn-ans">Lihat Kunci &amp; Pembahasan</button>
          <button class="btn btn-sm ${isM ? "btn-success" : ""} btn-m">${isM ? "✓ Sudah Paham" : "○ Tandai Paham"}</button>
          <button class="btn btn-sm ${isB ? "btn-warn" : ""} btn-b">${isB ? "★ Tersimpan" : "☆ Bookmark"}</button>
        </div>
        <div class="ans-panel">
          <div class="ans-final">Jawaban Akhir: ${fmtMath(it.answer)}</div>
          <div class="ans-exp"><strong>Pembahasan:</strong> ${fmtMath(it.explanation)}</div>
          ${it.calc ? `<div class="ans-calc">${fmtCalc(it.calc)}</div>` : ""}
          <div class="q-ref" style="margin:8px 0 0;">Referensi: ${esc(it.ref)}</div>
        </div>
      </div>
    `;
  }).join("");

  wrap.querySelectorAll(".q-card").forEach(card => {
    const id = card.dataset.id;
    const panel = card.querySelector(".ans-panel");
    const btnAns = card.querySelector(".btn-ans");
    btnAns.addEventListener("click", () => {
      const open = panel.classList.toggle("open");
      btnAns.textContent = open ? "Sembunyikan Kunci" : "Lihat Kunci & Pembahasan";
    });
    card.querySelector(".btn-m").addEventListener("click", () => {
      const nextVal = !state.mastered[id];
      state.mastered[id] = nextVal;
      if (nextVal) addXP(10, "Soal dikuasai!");
      else saveState();
      renderList(true);
    });
    card.querySelector(".btn-b").addEventListener("click", () => {
      state.bookmarked[id] = !state.bookmarked[id];
      saveState();
      renderList(true);
    });
    card.querySelector("textarea").addEventListener("input", (e) => {
      state.notes[id] = e.target.value;
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    });
  });

  const pag = document.getElementById("pagination");
  if (totalPages <= 1) { pag.innerHTML = ""; return; }
  const pages = [];
  for (let p = 1; p <= totalPages; p++) {
    if (p === 1 || p === totalPages || (p >= currentPage - 1 && p <= currentPage + 1)) {
      pages.push(p);
    } else if (pages[pages.length - 1] !== "...") {
      pages.push("...");
    }
  }
  let pHtml = `<button class="btn btn-sm" ${currentPage === 1 ? "disabled" : ""} onclick="goPage(${currentPage - 1})">← Prev</button>`;
  for (const p of pages) {
    if (p === "...") {
      pHtml += `<span style="display:inline-flex;align-items:center;padding:0 4px;color:var(--text-3);font-weight:700;">…</span>`;
    } else {
      pHtml += `<button class="btn btn-sm ${p === currentPage ? "btn-primary" : ""}" onclick="goPage(${p})">${p}</button>`;
    }
  }
  pHtml += `<button class="btn btn-sm" ${currentPage === totalPages ? "disabled" : ""} onclick="goPage(${currentPage + 1})">Next →</button>`;
  pag.innerHTML = pHtml;
}

window.goPage = function(p) {
  currentPage = p;
  renderList(true);
  window.scrollTo({ top: 0, behavior: "smooth" });
};

["searchInput", "packFilter", "docFilter", "statusFilter"].forEach(id => {
  document.getElementById(id).addEventListener("input", () => renderList(false));
  document.getElementById(id).addEventListener("change", () => renderList(false));
});
document.getElementById("btnExpandAll").addEventListener("click", () => {
  document.querySelectorAll("#questionList .ans-panel").forEach(p => p.classList.add("open"));
  document.querySelectorAll("#questionList .btn-ans").forEach(b => b.textContent = "Sembunyikan Kunci");
});
document.getElementById("btnCollapseAll").addEventListener("click", () => {
  document.querySelectorAll("#questionList .ans-panel").forEach(p => p.classList.remove("open"));
  document.querySelectorAll("#questionList .btn-ans").forEach(b => b.textContent = "Lihat Kunci & Pembahasan");
});

// === 3D FLASHCARDS ===
let fcDeck = [];
let fcIdx = 0;
const fcFlipper = document.getElementById("fcFlipper");

function buildFcDeck() {
  const pack = document.getElementById("fcPack").value;
  const doc = document.getElementById("fcDoc").value;
  const flt = document.getElementById("fcFilter").value;
  fcDeck = ITEMS.filter(it => {
    if (pack !== "ALL" && it.pack !== pack) return false;
    if (doc !== "ALL" && String(it.docId) !== doc) return false;
    if (flt === "UNMASTERED" && state.mastered[it.id]) return false;
    if (flt === "BOOKMARKED" && !state.bookmarked[it.id]) return false;
    return true;
  });
  fcIdx = 0;
  renderFc();
}

function renderFc() {
  fcFlipper.classList.remove("flipped");
  if (!fcDeck.length) {
    document.getElementById("fcCounter").textContent = "0 / 0";
    document.getElementById("fcFrontTags").innerHTML = "";
    document.getElementById("fcQText").textContent = "Semua kartu di filter ini sudah selesai! Coba ubah filter ke 'Semua Kartu'.";
    document.getElementById("fcQRef").textContent = "";
    return;
  }
  const it = fcDeck[fcIdx];
  const isM = !!state.mastered[it.id];
  const isB = !!state.bookmarked[it.id];
  document.getElementById("fcCounter").textContent = `${fcIdx + 1} / ${fcDeck.length}`;
  document.getElementById("fcFrontTags").innerHTML = `
    <span class="tag">${esc(it.code)}</span>
    <span class="tag tag-neutral">${esc(it.packLabel)}</span>
    <span class="tag tag-neutral" style="border-left:3px solid ${it.docColor}">${esc(it.docShort)}</span>
    ${isM ? '<span class="tag tag-ok">✓ Dikuasai</span>' : ''}
    ${isB ? '<span class="tag tag-bm">★ Bookmark</span>' : ''}
  `;
  document.getElementById("fcQText").innerHTML = fmtMath(it.question);
  document.getElementById("fcQRef").textContent = "Sumber: " + it.source;
  document.getElementById("fcAnsFinal").innerHTML = "Jawaban Akhir: " + fmtMath(it.answer);
  document.getElementById("fcAnsExp").innerHTML = "<strong>Pembahasan:</strong> " + fmtMath(it.explanation);
  const calcEl = document.getElementById("fcAnsCalc");
  if (it.calc) {
    calcEl.style.display = "block";
    calcEl.innerHTML = fmtCalc(it.calc);
  } else {
    calcEl.style.display = "none";
  }
}

fcFlipper.addEventListener("click", () => fcFlipper.classList.toggle("flipped"));
let fcTouchX = 0, fcTouchY = 0;
fcFlipper.addEventListener("touchstart", (e) => {
  fcTouchX = e.changedTouches[0].clientX;
  fcTouchY = e.changedTouches[0].clientY;
}, { passive: true });
fcFlipper.addEventListener("touchend", (e) => {
  const dx = e.changedTouches[0].clientX - fcTouchX;
  const dy = e.changedTouches[0].clientY - fcTouchY;
  if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.4) {
    if (dx < 0) document.getElementById("btnFcNext").click();
    else document.getElementById("btnFcPrev").click();
  }
}, { passive: true });
["fcPack", "fcDoc", "fcFilter"].forEach(id => document.getElementById(id).addEventListener("change", buildFcDeck));
document.getElementById("btnFcShuffle").addEventListener("click", () => {
  fcDeck.sort(() => Math.random() - 0.5);
  fcIdx = 0;
  renderFc();
  toast("Urutan flashcard diacak!");
});
document.getElementById("btnFcPrev").addEventListener("click", () => { if (fcIdx > 0) { fcIdx--; renderFc(); } });
document.getElementById("btnFcNext").addEventListener("click", () => { if (fcIdx < fcDeck.length - 1) { fcIdx++; renderFc(); } });
document.getElementById("btnFcAgain").addEventListener("click", () => {
  if (!fcDeck.length) return;
  const cur = fcDeck[fcIdx];
  state.mastered[cur.id] = false;
  state.bookmarked[cur.id] = true;
  saveState();
  toast("Ditandai untuk diulang nanti");
  if (fcIdx < fcDeck.length - 1) fcIdx++;
  renderFc();
});
document.getElementById("btnFcMaster").addEventListener("click", () => {
  if (!fcDeck.length) return;
  const cur = fcDeck[fcIdx];
  if (!state.mastered[cur.id]) {
    state.mastered[cur.id] = true;
    addXP(10, "Kartu dikuasai!");
  }
  if (fcIdx < fcDeck.length - 1) fcIdx++;
  renderFc();
});
document.getElementById("btnFcBookmark").addEventListener("click", () => {
  if (!fcDeck.length) return;
  const cur = fcDeck[fcIdx];
  state.bookmarked[cur.id] = !state.bookmarked[cur.id];
  saveState();
  renderFc();
});

document.addEventListener("keydown", (e) => {
  if (!document.getElementById("view-flashcard").classList.contains("active")) return;
  if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) return;
  if (e.code === "Space") { e.preventDefault(); fcFlipper.classList.toggle("flipped"); }
  else if (e.code === "ArrowRight") document.getElementById("btnFcNext").click();
  else if (e.code === "ArrowLeft") document.getElementById("btnFcPrev").click();
  else if (e.key.toLowerCase() === "m") document.getElementById("btnFcMaster").click();
  else if (e.key.toLowerCase() === "b") document.getElementById("btnFcBookmark").click();
});

// === QUIZ MODE ===
let quizItems = [];
let quizTimerInt = null;
let quizSec = 0;
let quizGrades = {};
let quizAwarded = false;

function fmtTime(sec) {
  return `${String(Math.floor(sec/60)).padStart(2,"0")}:${String(sec%60).padStart(2,"0")}`;
}

document.getElementById("btnStartQuiz").addEventListener("click", () => {
  const src = document.getElementById("quizSource").value;
  const mins = parseInt(document.getElementById("quizDuration").value, 10);
  if (src === "RAND15" || src === "RAND25") {
    const n = src === "RAND15" ? 15 : 25;
    quizItems = ITEMS.slice().sort(() => Math.random() - 0.5).slice(0, n);
  } else {
    quizItems = ITEMS.filter(it => it.pack === src);
  }
  quizGrades = {};
  quizAwarded = false;
  quizSec = mins * 60;
  document.getElementById("quizSetup").style.display = "none";
  document.getElementById("quizActive").style.display = "block";
  document.getElementById("quizScoreHero").style.display = "none";
  document.getElementById("btnFinishQuiz").style.display = "inline-flex";
  document.getElementById("quizTitle").textContent = document.getElementById("quizSource").selectedOptions[0].text;
  document.getElementById("quizSub").textContent = `${quizItems.length} soal • Ketik jawaban lalu klik Selesai & Koreksi`;
  document.getElementById("quizTimer").textContent = fmtTime(quizSec);

  document.getElementById("quizQuestions").innerHTML = quizItems.map((it, i) => `
    <div class="q-card" data-qidx="${i}">
      <div class="tags" style="margin-bottom:8px;">
        <span class="tag">Soal ${i + 1} (${esc(it.code)})</span>
        <span class="tag tag-neutral" style="border-left:3px solid ${it.docColor}">${esc(it.docShort)}</span>
      </div>
      <div class="q-body">${fmtMath(it.question)}</div>
      <textarea class="scratch" placeholder="Tulis jawabanmu di sini..."></textarea>
      <div class="ans-panel">
        <div class="ans-final">Kunci Resmi: ${fmtMath(it.answer)}</div>
        <div class="ans-exp"><strong>Pembahasan:</strong> ${fmtMath(it.explanation)}</div>
        ${it.calc ? `<div class="ans-calc">${fmtCalc(it.calc)}</div>` : ""}
        <div class="q-actions quiz-grade-row" style="margin-top:10px;">
          <span class="quiz-grade-label" style="font-size:0.8rem; font-weight:700; color:var(--text-2);">Nilai Mandiri:</span>
          <button class="btn btn-sm btn-g" data-v="1">✓ Benar</button>
          <button class="btn btn-sm btn-g" data-v="0.5">◐ Setengah</button>
          <button class="btn btn-sm btn-g" data-v="0">✗ Salah</button>
        </div>
      </div>
    </div>
  `).join("");

  clearInterval(quizTimerInt);
  quizTimerInt = setInterval(() => {
    quizSec--;
    document.getElementById("quizTimer").textContent = fmtTime(Math.max(0, quizSec));
    if (quizSec <= 0) finishQuiz();
  }, 1000);
});

function gradeLetter(pct) {
  if (pct >= 86) return "A (Sangat Siap EAS!)";
  if (pct >= 76) return "AB (Mantap)";
  if (pct >= 66) return "B (Cukup Baik)";
  if (pct >= 56) return "BC (Perlu Review)";
  return "C (Ayo Latih Lagi)";
}

function updateScoreHero() {
  const vals = Object.values(quizGrades);
  const sum = vals.reduce((a, b) => a + b, 0);
  const pct = Math.round((sum / quizItems.length) * 100);
  const hero = document.getElementById("quizScoreHero");
  hero.style.display = "flex";
  hero.innerHTML = `
    <div>
      <div style="font-size:0.78rem; font-weight:700; text-transform:uppercase; color:var(--success);">Hasil Koreksi Mandiri</div>
      <div style="font-size:1.35rem; font-weight:800;">Skor: ${sum} / ${quizItems.length} (${pct}%) — ${gradeLetter(pct)}</div>
      <div style="font-size:0.82rem; color:var(--text-2);">Sudah dinilai: ${vals.length} dari ${quizItems.length} soal.</div>
    </div>
    <button class="btn btn-primary btn-sm" onclick="document.getElementById('btnCancelQuiz').click()">Ujian Baru</button>
  `;
}

function finishQuiz() {
  clearInterval(quizTimerInt);
  document.getElementById("btnFinishQuiz").style.display = "none";
  if (!quizAwarded) {
    quizAwarded = true;
    addXP(50, "Simulasi ujian selesai!");
  }
  document.querySelectorAll("#quizQuestions .ans-panel").forEach(p => p.classList.add("open"));
  document.querySelectorAll("#quizQuestions .q-card").forEach(card => {
    const idx = card.dataset.qidx;
    card.querySelectorAll(".btn-g").forEach(btn => {
      btn.onclick = () => {
        quizGrades[idx] = parseFloat(btn.dataset.v);
        card.querySelectorAll(".btn-g").forEach(x => x.classList.remove("btn-success", "btn-warn", "btn-danger"));
        btn.classList.add(btn.dataset.v === "1" ? "btn-success" : btn.dataset.v === "0.5" ? "btn-warn" : "btn-danger");
        updateScoreHero();
      };
    });
  });
  updateScoreHero();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.getElementById("btnFinishQuiz").addEventListener("click", finishQuiz);
document.getElementById("btnCancelQuiz").addEventListener("click", () => {
  clearInterval(quizTimerInt);
  document.getElementById("quizActive").style.display = "none";
  document.getElementById("quizSetup").style.display = "block";
});

// === COVERAGE MAP ===
function renderMap() {
  const q = document.getElementById("mapSearch").value.trim().toLowerCase();
  const wrap = document.getElementById("coverageContainer");
  wrap.innerHTML = COVERAGE_MAP.map((doc, i) => {
    const rows = doc.rows.filter(r => !q || (r.topic + " " + r.concept + " " + r.formula + " " + r.visual).toLowerCase().includes(q));
    if (!rows.length) return "";
    return `
      <details class="acc" ${i === 0 || q ? "open" : ""}>
        <summary>
          <span style="display:flex; align-items:center; gap:10px;">
            <span class="mod-dot" style="background:${doc.color}; margin:0;"></span>
            ${esc(doc.docName)}
          </span>
          <span class="tag tag-neutral">${rows.length} topik • ${doc.pages} hal</span>
        </summary>
        <div class="tbl-wrap">
          <table class="modern-tbl">
            <thead>
              <tr>
                <th style="width:9%;">Hal.</th>
                <th style="width:20%;">Topik</th>
                <th style="width:40%;">Konsep Inti</th>
                <th style="width:18%;">Rumus / Kriteria</th>
                <th style="width:13%;">Visual / Tabel</th>
              </tr>
            </thead>
            <tbody>
              ${rows.map(r => `
                <tr>
                  <td data-label="Halaman"><strong>${esc(r.page)}</strong></td>
                  <td data-label="Topik"><strong>${esc(r.topic)}</strong></td>
                  <td data-label="Konsep Inti">${fmtMath(r.concept)}</td>
                  <td data-label="Rumus / Kriteria">${r.formula !== "—" ? `<code class="fx">${fmtMath(r.formula)}</code>` : "—"}</td>
                  <td data-label="Visual / Tabel" style="color:var(--text-2);">${esc(r.visual)}</td>
                </tr>
              `).join("")}
            </tbody>
          </table>
        </div>
      </details>
    `;
  }).join("");
}
document.getElementById("mapSearch").addEventListener("input", renderMap);

// Init
renderDashboard();
renderList();
renderMap();
</script>
</body>
</html>
"""


def main():
    items, coverage = build_dataset()
    items_json = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    coverage_json = json.dumps(coverage, ensure_ascii=False).replace("</", "<\\/")
    formulas_json = json.dumps(CHEAT_FORMULAS, ensure_ascii=False).replace("</", "<\\/")

    html_out = (
        HTML_TEMPLATE
        .replace("__ITEMS_JSON__", items_json)
        .replace("__COVERAGE_JSON__", coverage_json)
        .replace("__FORMULAS_JSON__", formulas_json)
    )
    out_path = BASE_DIR / "Bank_Soal_Interaktif_EAS_TMP.html"
    index_path = BASE_DIR / "index.html"
    out_path.write_text(html_out, encoding="utf-8")
    index_path.write_text(html_out, encoding="utf-8")
    print(f"SUCCESS: {out_path} & {index_path} | {len(items)} soal | {out_path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
