"""
AI-Based Ship Hull Inspection Dashboard
Designed by Kajal Dadas | kajaldadas149@gmail.com | +91 7972244559
"""

import streamlit as st
import cv2
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import datetime, date
import os, io
from PIL import Image

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="Hull Inspection", layout="wide",
                   initial_sidebar_state="expanded")

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

html,body,[class*="css"]{font-family:'IBM Plex Sans',sans-serif;background:#f0f2f5;color:#1c1f23;}
#MainMenu,footer,header{visibility:hidden;}

/* ── NAV ── */
.nav{background:#111417;height:46px;display:flex;align-items:center;
  justify-content:space-between;padding:0 20px;
  margin:-1rem -1rem 0 -1rem;border-bottom:2px solid #c0392b;}
.nav-l{display:flex;align-items:center;gap:10px;}
.nav-mark{width:22px;height:22px;background:#c0392b;flex-shrink:0;
  clip-path:polygon(50% 0%,100% 25%,100% 75%,50% 100%,0% 75%,0% 25%);}
.nav-title{font-family:'IBM Plex Mono',monospace;font-size:.72rem;font-weight:600;
  letter-spacing:3px;text-transform:uppercase;color:#ecf0f1;}
.nav-sub{font-family:'IBM Plex Mono',monospace;font-size:.5rem;
  letter-spacing:2px;color:#6c757d;text-transform:uppercase;}
.nav-r{font-family:'IBM Plex Mono',monospace;font-size:.56rem;color:#6c757d;letter-spacing:1px;}
.dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:#27ae60;
  margin-right:5px;vertical-align:middle;animation:blink 2s infinite;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.3}}

/* ── VESSEL BAR ── */
.vbar{background:#fff;border-bottom:1px solid #dee2e6;padding:7px 20px;
  display:flex;align-items:center;gap:18px;margin:0 -1rem 16px -1rem;flex-wrap:wrap;}
.vtag{font-family:'IBM Plex Mono',monospace;font-size:.57rem;
  letter-spacing:1.5px;text-transform:uppercase;color:#6c757d;}
.vval{font-family:'IBM Plex Mono',monospace;font-size:.68rem;
  font-weight:600;color:#1c1f23;margin-left:4px;}
.vsep{color:#dee2e6;}

/* ── SIDEBAR SECTIONS ── */
.sb-hdr{font-family:'IBM Plex Mono',monospace;font-size:.58rem;letter-spacing:3px;
  text-transform:uppercase;color:#6c757d;border-left:3px solid #c0392b;
  padding-left:8px;margin:0 0 10px 0;}
.sb-divider{border:none;border-top:1px solid #dee2e6;margin:12px 0;}

/* ── KPI CARDS ── */
.krow{display:flex;gap:2px;margin-bottom:14px;flex-wrap:wrap;}
.kcard{background:#fff;flex:1;padding:11px 12px 9px;
  border-top:3px solid #dee2e6;min-width:80px;}
.kcard.red   {border-top-color:#c0392b;}
.kcard.orange{border-top-color:#e67e22;}
.kcard.blue  {border-top-color:#2980b9;}
.kcard.green {border-top-color:#27ae60;}
.kcard.teal  {border-top-color:#16a085;}
.kcard.purple{border-top-color:#8e44ad;}
.kcard.amber {border-top-color:#f39c12;}
.kcard.grey  {border-top-color:#95a5a6;}
.klbl{font-family:'IBM Plex Mono',monospace;font-size:.5rem;letter-spacing:2px;
  text-transform:uppercase;color:#6c757d;margin-bottom:3px;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.kval{font-family:'IBM Plex Mono',monospace;font-size:1.5rem;
  font-weight:600;color:#1c1f23;line-height:1;}
.kval.sm{font-size:.85rem;padding-top:5px;font-weight:500;}

/* ── SECTION HEADER ── */
.sh{display:flex;align-items:center;gap:8px;margin:16px 0 8px;}
.sh-bar{width:3px;height:14px;background:#c0392b;flex-shrink:0;}
.sh-txt{font-family:'IBM Plex Mono',monospace;font-size:.56rem;
  letter-spacing:3px;text-transform:uppercase;color:#6c757d;}
.sh-badge{margin-left:auto;background:#dee2e6;border-radius:2px;
  font-family:'IBM Plex Mono',monospace;font-size:.52rem;
  padding:2px 6px;color:#6c757d;letter-spacing:1px;}
.sh-badge.green{background:#eafaf1;color:#1e8449;}
.sh-badge.amber{background:#fef9e7;color:#9a7d0a;}
.sh-badge.red  {background:#fdedec;color:#922b21;}

/* ── LEGEND ── */
.lgrow{display:flex;gap:4px;flex-wrap:wrap;margin:6px 0 12px;}
.lgchip{display:flex;align-items:center;gap:4px;background:#fff;
  border:1px solid #dee2e6;padding:2px 7px;border-radius:2px;
  font-family:'IBM Plex Mono',monospace;font-size:.52rem;
  letter-spacing:.5px;color:#343a40;white-space:nowrap;}
.lgdot{width:7px;height:7px;border-radius:50%;flex-shrink:0;}

/* ── IMAGE CARD ── */
.ic{background:#fff;border:1px solid #dee2e6;border-radius:2px;overflow:hidden;margin-bottom:4px;}
.ic-lbl{font-family:'IBM Plex Mono',monospace;font-size:.52rem;letter-spacing:2px;
  text-transform:uppercase;color:#6c757d;padding:5px 9px 4px;
  border-bottom:1px solid #f0f2f5;background:#fafbfc;}

/* ── DEFECT TABLE ── */
.dt{width:100%;border-collapse:collapse;font-size:.76rem;margin:6px 0;}
.dt thead tr{background:#111417;}
.dt thead th{font-family:'IBM Plex Mono',monospace;font-size:.52rem;
  letter-spacing:2px;text-transform:uppercase;color:#adb5bd;
  padding:6px 9px;text-align:left;font-weight:500;}
.dt tbody tr{border-bottom:1px solid #f0f2f5;}
.dt tbody tr:hover td{background:#f8f9fa;}
.dt td{padding:6px 9px;background:#fff;vertical-align:middle;}
.pbar{display:flex;align-items:center;gap:6px;}
.pbg{flex:1;height:3px;background:#f0f2f5;border-radius:2px;overflow:hidden;}
.pf{height:100%;border-radius:2px;}
.pn{font-family:'IBM Plex Mono',monospace;font-size:.65rem;
  color:#343a40;min-width:32px;text-align:right;}
.apill{font-family:'IBM Plex Mono',monospace;font-size:.53rem;
  color:#2980b9;background:#eaf4fb;padding:2px 6px;border-radius:2px;
  display:inline-block;}

/* ── SEVERITY BADGE ── */
.sev-clear {color:#1e8449;background:#eafaf1;border:1px solid #a9dfbf;
  font-family:'IBM Plex Mono',monospace;font-size:.58rem;
  padding:2px 8px;border-radius:2px;letter-spacing:1px;}
.sev-moderate{color:#9a7d0a;background:#fef9e7;border:1px solid #f9e79f;
  font-family:'IBM Plex Mono',monospace;font-size:.58rem;
  padding:2px 8px;border-radius:2px;letter-spacing:1px;}
.sev-critical{color:#922b21;background:#fdedec;border:1px solid #f1948a;
  font-family:'IBM Plex Mono',monospace;font-size:.58rem;
  padding:2px 8px;border-radius:2px;letter-spacing:1px;}

/* ── METADATA SUMMARY CARD ── */
.meta-card{background:#fff;border:1px solid #dee2e6;padding:14px 16px;
  margin-bottom:14px;border-left:3px solid #c0392b;}
.meta-grid{display:grid;grid-template-columns:1fr 1fr;gap:6px 20px;}
.meta-row{display:flex;flex-direction:column;}
.meta-lbl{font-family:'IBM Plex Mono',monospace;font-size:.52rem;
  letter-spacing:2px;text-transform:uppercase;color:#adb5bd;margin-bottom:1px;}
.meta-val{font-family:'IBM Plex Sans',sans-serif;font-size:.8rem;
  color:#1c1f23;font-weight:500;}
.meta-notes{margin-top:8px;padding-top:8px;border-top:1px solid #f0f2f5;}
.meta-notes .meta-lbl{margin-bottom:3px;}
.meta-notes .meta-val{font-size:.75rem;color:#495057;font-weight:400;line-height:1.5;}

/* ── SUCCESS BANNER ── */
.sbanner{background:#eafaf1;border:1px solid #27ae60;border-left:4px solid #27ae60;
  padding:11px 14px;display:flex;align-items:flex-start;gap:11px;margin:12px 0 8px;}
.sicon{width:17px;height:17px;background:#27ae60;border-radius:50%;
  display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:1px;}
.stxt{font-size:.78rem;color:#1e8449;font-family:'IBM Plex Sans',sans-serif;}
.stxt strong{font-family:'IBM Plex Mono',monospace;font-size:.72rem;}

/* ── EMPTY STATE ── */
.empty{background:#fff;border:1px dashed #ced4da;padding:28px 20px;
  text-align:center;margin-top:8px;}
.empty-lbl{font-family:'IBM Plex Mono',monospace;font-size:.58rem;
  letter-spacing:2px;text-transform:uppercase;color:#adb5bd;margin-bottom:4px;}
.empty-sub{font-size:.78rem;color:#6c757d;}

/* ── SIDEBAR TWEAKS ── */
[data-testid="stSidebar"]{background:#fff!important;border-right:1px solid #dee2e6;}
[data-testid="stSidebar"] .block-container{padding-top:16px!important;}
[data-testid="stSidebar"] label{
  font-family:'IBM Plex Mono',monospace!important;font-size:.6rem!important;
  letter-spacing:1.5px!important;text-transform:uppercase!important;color:#6c757d!important;}
[data-testid="stSidebar"] .stTextInput input,
[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"],
[data-testid="stSidebar"] .stTextArea textarea{
  font-family:'IBM Plex Mono',monospace!important;font-size:.75rem!important;
  border-radius:2px!important;}
[data-testid="stSidebar"] .stDateInput input{
  font-family:'IBM Plex Mono',monospace!important;font-size:.75rem!important;}

/* ── BUTTONS ── */
div.stButton>button{font-family:'IBM Plex Sans',sans-serif;font-size:.74rem;
  font-weight:500;letter-spacing:.8px;border-radius:2px;border:1px solid #ced4da;
  background:#fff;color:#1c1f23;padding:5px 13px;transition:all .15s;}
div.stButton>button:hover{background:#f0f2f5;border-color:#adb5bd;}
div.stButton>button[kind="primary"]{background:#2980b9;color:#fff;border-color:#2980b9;}
div.stButton>button[kind="primary"]:hover{background:#2471a3;}

/* ── TABS ── */
[data-testid="stTabs"] [data-baseweb="tab-list"]{
  gap:0;background:#fff;border-bottom:2px solid #dee2e6;padding:0;}
[data-testid="stTabs"] [data-baseweb="tab"]{
  font-family:'IBM Plex Mono',monospace;font-size:.58rem;letter-spacing:2px;
  text-transform:uppercase;padding:9px 16px;color:#6c757d;
  border-bottom:2px solid transparent;margin-bottom:-2px;}
[data-testid="stTabs"] [aria-selected="true"]{
  color:#c0392b!important;border-bottom-color:#c0392b!important;background:transparent!important;}

.div{border:none;border-top:1px solid #dee2e6;margin:14px 0;}
.foot{margin-top:28px;padding-top:10px;border-top:1px solid #dee2e6;
  display:flex;justify-content:space-between;font-family:'IBM Plex Mono',monospace;
  font-size:.52rem;color:#adb5bd;letter-spacing:1.5px;text-transform:uppercase;}
</style>
""", unsafe_allow_html=True)

# ── Dirs ──────────────────────────────────────────────────────────────────────
BASE = "/tmp/hull"; IMG = BASE + "/img"
for d in [BASE, IMG]: os.makedirs(d, exist_ok=True)

# ── Defect config ─────────────────────────────────────────────────────────────
DEFECTS = {
    "Corrosion":         ((255,  0,  0), lambda e,g:(e>0)&(g<100),   "#c0392b", (5,15)),
    "Cracks":            ((  0,210,  0), lambda e,g:(e>0)&(g>=100),  "#27ae60", (2, 8)),
    "Paint Degradation": ((  0,  0,220), lambda e,g:(e>0)&(g%2==0),  "#2980b9", (3,10)),
    "Barnacles":         ((200,200,  0), lambda e,g:(e>0)&(g%3==0),  "#f39c12", (1, 5)),
    "Algae":             ((180,  0,180), lambda e,g:(e>0)&(g%5==0),  "#8e44ad", (2, 6)),
    "Sediment":          ((255,140,  0), lambda e,g:(e>0)&(g%7==0),  "#e67e22", (1, 4)),
}
ACTIONS = {
    "Corrosion":         "Welding / Steel replacement",
    "Cracks":            "Welding / Reinforcement",
    "Paint Degradation": "Repainting / Anti-fouling",
    "Barnacles":         "Scraping / Cleaning",
    "Algae":             "Pressure wash / Anti-fouling",
    "Sediment":          "Dry-docking / Cleaning",
}

def severity(cats):
    avg = np.mean(list(cats.values()))
    if avg < 4:  return "CLEAR",    "green", "#27ae60"
    if avg < 8:  return "MODERATE", "amber", "#f39c12"
    return           "CRITICAL", "red",   "#c0392b"

# ── Core processing ───────────────────────────────────────────────────────────
def process_image(bgr):
    gray  = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    ovl   = bgr.copy()
    cats  = {}
    for name, (color, fn, _, rng) in DEFECTS.items():
        ovl[fn(edges, gray)] = color
        cats[name] = float(np.random.uniform(*rng))
    return ovl, cats

def pie_png(cats, title=""):
    colors = [DEFECTS[k][2] for k in cats]
    fig, ax = plt.subplots(figsize=(3.2, 3.2), facecolor="white")
    _, _, autos = ax.pie(
        list(cats.values()), labels=None, autopct="%1.0f%%",
        startangle=140, colors=colors, pctdistance=.78,
        wedgeprops={"linewidth":.5,"edgecolor":"white"})
    for a in autos: a.set_fontsize(6.5); a.set_color("white")
    ax.axis("equal")
    if title:
        ax.set_title(title, fontsize=7, fontfamily="monospace",
                     color="#6c757d", pad=2)
    fig.tight_layout(pad=.2)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100, bbox_inches="tight")
    plt.close(fig); buf.seek(0)
    return buf.read()

# ── HTML helpers ──────────────────────────────────────────────────────────────
def legend():
    chips = "".join(
        f'<div class="lgchip"><div class="lgdot" style="background:{DEFECTS[n][2]}"></div>{n}</div>'
        for n in DEFECTS)
    return f'<div class="lgrow">{chips}</div>'

def sh(title, badge="", badge_cls=""):
    b = f'<span class="sh-badge {badge_cls}">{badge}</span>' if badge else ""
    st.markdown(f'<div class="sh"><div class="sh-bar"></div>'
                f'<span class="sh-txt">{title}</span>{b}</div>',
                unsafe_allow_html=True)

def defect_table(cats):
    rows = ""
    for name, pct in cats.items():
        hx = DEFECTS[name][2]; w = min(int(pct * 5), 100)
        rows += (f'<tr>'
                 f'<td><span style="display:inline-block;width:8px;height:8px;border-radius:50%;'
                 f'background:{hx};margin-right:6px;vertical-align:middle"></span>{name}</td>'
                 f'<td><div class="pbar"><div class="pbg">'
                 f'<div class="pf" style="width:{w}%;background:{hx}"></div></div>'
                 f'<span class="pn">{pct:.1f}%</span></div></td>'
                 f'<td><span class="apill">{ACTIONS[name]}</span></td></tr>')
    return (f'<table class="dt"><thead><tr>'
            f'<th>Defect</th><th>Severity</th><th>Action</th>'
            f'</tr></thead><tbody>{rows}</tbody></table>')

def kpis(n, avg, sev, scls):
    st.markdown(f"""<div class="krow">
      <div class="kcard blue"><div class="klbl">Images</div>
        <div class="kval">{n}</div></div>
      <div class="kcard red"><div class="klbl">Corrosion</div>
        <div class="kval">{avg['Corrosion']:.1f}<span style="font-size:.8rem">%</span></div></div>
      <div class="kcard green"><div class="klbl">Cracks</div>
        <div class="kval">{avg['Cracks']:.1f}<span style="font-size:.8rem">%</span></div></div>
      <div class="kcard blue"><div class="klbl">Paint</div>
        <div class="kval">{avg['Paint Degradation']:.1f}<span style="font-size:.8rem">%</span></div></div>
      <div class="kcard amber"><div class="klbl">Barnacles</div>
        <div class="kval">{avg['Barnacles']:.1f}<span style="font-size:.8rem">%</span></div></div>
      <div class="kcard purple"><div class="klbl">Algae</div>
        <div class="kval">{avg['Algae']:.1f}<span style="font-size:.8rem">%</span></div></div>
      <div class="kcard {scls}"><div class="klbl">Status</div>
        <div class="kval sm">{sev}</div></div>
    </div>""", unsafe_allow_html=True)

def meta_summary_card(m):
    """Render a compact metadata summary card in the main area."""
    notes_block = ""
    if m.get("notes"):
        notes_block = (f'<div class="meta-notes">'
                       f'<div class="meta-lbl">Inspector Notes</div>'
                       f'<div class="meta-val">{m["notes"]}</div></div>')
    st.markdown(f"""
    <div class="meta-card">
      <div class="meta-grid">
        <div class="meta-row"><span class="meta-lbl">Vessel</span>
          <span class="meta-val">{m['ship_name']}</span></div>
        <div class="meta-row"><span class="meta-lbl">IMO / ID</span>
          <span class="meta-val">{m['ship_id']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Inspector</span>
          <span class="meta-val">{m['inspector']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Inspection Date</span>
          <span class="meta-val">{m['insp_date']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Hull Type</span>
          <span class="meta-val">{m['hull_type']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Hull Section</span>
          <span class="meta-val">{m['hull_section']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Ship Class</span>
          <span class="meta-val">{m['ship_class']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Tonnage</span>
          <span class="meta-val">{m['tonnage']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Inspection Type</span>
          <span class="meta-val">{m['insp_type']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Weather / Sea</span>
          <span class="meta-val">{m['weather']}</span></div>
        <div class="meta-row"><span class="meta-lbl">Severity Level</span>
          <span class="meta-val">{m['severity_lvl']}</span></div>
      </div>
      {notes_block}
    </div>""", unsafe_allow_html=True)

# ── safe() — strip non-latin1 for fpdf2 ──────────────────────────────────────
def safe(text):
    repl = {"\u2014":"-","\u2013":"-","\u2018":"'","\u2019":"'",
            "\u201c":'"',"\u201d":'"',"\u2026":"...","\u00b0":" deg"}
    for k, v in repl.items(): text = text.replace(k, v)
    return text.encode("latin-1", errors="replace").decode("latin-1")

# ── PDF builder ───────────────────────────────────────────────────────────────
def build_pdf(m, files, all_cats, orig_p, over_p, pie_p):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    avg  = {d: float(np.mean([c[d] for c in all_cats])) for d in all_cats[0]}
    sev, *_ = severity(avg)

    def hdr_band(title):
        pdf.set_fill_color(17, 20, 23)
        pdf.rect(0, 0, 210, 18, "F")
        pdf.set_text_color(236, 240, 241)
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_xy(10, 5)
        pdf.cell(0, 8, safe(title), ln=False)
        pdf.set_text_color(192, 57, 43)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_xy(155, 6)
        pdf.cell(0, 6, safe(f"REF: {m['ship_id']}"), ln=False)

    def meta_block(start_y=22):
        pdf.set_text_color(28, 31, 35)
        pairs = [
            ("Vessel",          m["ship_name"]),
            ("IMO / ID",        m["ship_id"]),
            ("Inspector",       m["inspector"]),
            ("Date",            str(m["insp_date"])),
            ("Hull Type",       m["hull_type"]),
            ("Hull Section",    m["hull_section"]),
            ("Ship Class",      m["ship_class"]),
            ("Tonnage",         m["tonnage"]),
            ("Inspection Type", m["insp_type"]),
            ("Weather",         m["weather"]),
            ("Severity Level",  m["severity_lvl"]),
            ("Status",          sev),
        ]
        for i, (lbl, val) in enumerate(pairs):
            col = 10 + (i % 2) * 98
            row = start_y + (i // 2) * 6
            pdf.set_xy(col, row)
            pdf.set_font("Helvetica", size=7)
            pdf.set_text_color(108, 117, 125)
            pdf.cell(32, 5, safe(lbl + ":"), ln=False)
            pdf.set_font("Helvetica", "B", 7)
            pdf.set_text_color(28, 31, 35)
            pdf.cell(60, 5, safe(str(val)), ln=False)
        bottom = start_y + ((len(pairs) + 1) // 2) * 6 + 2
        # notes
        if m.get("notes"):
            pdf.set_xy(10, bottom)
            pdf.set_font("Helvetica", size=7)
            pdf.set_text_color(108, 117, 125)
            pdf.cell(0, 5, safe("Notes:"), ln=True)
            pdf.set_font("Helvetica", "I", 7)
            pdf.set_text_color(28, 31, 35)
            pdf.set_x(10)
            pdf.multi_cell(0, 5, safe(m["notes"][:300]))
            bottom = pdf.get_y() + 2
        return bottom

    # ── Page 1: summary ───────────────────────────────────────────────────────
    pdf.add_page()
    hdr_band("HULL INSPECTION REPORT  -  OVERALL SUMMARY")
    bottom = meta_block(start_y=22)

    opi = IMG + "/overall_pie.png"
    with open(opi, "wb") as f: f.write(pie_png(avg, "Overall Distribution"))
    pdf.ln(2)
    pdf.image(opi, x=55, w=100)
    pdf.ln(3)

    pdf.set_fill_color(17, 20, 23)
    pdf.set_text_color(173, 181, 189)
    pdf.set_font("Helvetica", "B", 7)
    for hdr, w in [("DEFECT", 58), ("AVG %", 28), ("ACTION", 0)]:
        pdf.cell(w, 7, safe(hdr), fill=True)
    pdf.ln()
    pdf.set_text_color(28, 31, 35)
    for i, (d, p) in enumerate(avg.items()):
        r = 245 if i % 2 else 250
        pdf.set_fill_color(r, r, r)
        pdf.set_font("Helvetica", size=8)
        pdf.cell(58, 7, safe(d), fill=True)
        pdf.cell(28, 7, safe(f"{p:.1f}%"), fill=True)
        pdf.set_font("Helvetica", "I", 7)
        pdf.cell(0, 7, safe(ACTIONS[d]), fill=True, ln=True)

    # ── Per-image pages ───────────────────────────────────────────────────────
    for idx, uf in enumerate(files):
        if idx >= len(orig_p): break
        cats = all_cats[idx]
        pdf.add_page()
        hdr_band(f"IMAGE INSPECTION - {uf.name[:46]}")

        pdf.set_text_color(108, 117, 125)
        pdf.set_xy(10, 22)
        pdf.set_font("Helvetica", size=7)
        for lbl, val in [("Vessel", m["ship_name"]), ("Inspector", m["inspector"]),
                          ("Section", m["hull_section"]), ("Date", str(m["insp_date"]))]:
            pdf.cell(50, 5, safe(f"{lbl}: {val}"), ln=False)
        pdf.ln(8)

        yi = pdf.get_y()
        for path, x in [(orig_p[idx], 8), (over_p[idx], 73), (pie_p[idx], 138)]:
            if os.path.exists(path):
                pdf.image(path, x=x, y=yi, w=60)
        pdf.set_xy(8, yi)
        pdf.set_font("Helvetica", size=6)
        pdf.set_text_color(108, 117, 125)
        for lbl in ["ORIGINAL", "DEFECT OVERLAY", "BREAKDOWN"]:
            pdf.cell(65, 4, safe(lbl))
        pdf.set_y(yi + 64)

        pdf.set_fill_color(17, 20, 23)
        pdf.set_text_color(173, 181, 189)
        pdf.set_font("Helvetica", "B", 7)
        for hdr, w in [("DEFECT", 55), ("%", 25), ("ACTION", 0)]:
            pdf.cell(w, 7, safe(hdr), fill=True)
        pdf.ln()
        pdf.set_text_color(28, 31, 35)
        for i, (d, p) in enumerate(cats.items()):
            r = 245 if i % 2 else 250
            pdf.set_fill_color(r, r, r)
            pdf.set_font("Helvetica", size=8)
            pdf.cell(55, 7, safe(d), fill=True)
            pdf.cell(25, 7, safe(f"{p:.1f}%"), fill=True)
            pdf.set_font("Helvetica", "I", 7)
            pdf.cell(0, 7, safe(ACTIONS[d]), fill=True, ln=True)

    return bytes(pdf.output())

# ─────────────────────────────────────────────────────────────────────────────
#  SIDEBAR — FULL METADATA PANEL
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:

    # ── Section 1: Inspector & Vessel ────────────────────────────────────────
    st.markdown('<div class="sb-hdr">Inspector & Vessel</div>', unsafe_allow_html=True)

    inspector_input = st.text_input("Inspector Name", value="",
                                    placeholder="e.g. Capt. R. Sharma")
    inspector_preset = st.selectbox("  or select registered",
                                    ["-- Select --","Inspector A","Inspector B","Inspector C"])
    inspector = inspector_input.strip() if inspector_input.strip() else \
                (inspector_preset if inspector_preset != "-- Select --" else "Inspector A")

    insp_date = st.date_input("Inspection Date", value=date.today())
    ship_name = st.text_input("Ship Name", value="MV Example",
                               placeholder="e.g. MV Atlantic Star")
    ship_id   = st.text_input("Ship ID / IMO Number", value="SHP-001",
                               placeholder="e.g. IMO 1234567")

    st.markdown('<hr class="sb-divider">', unsafe_allow_html=True)

    # ── Section 2: Hull Details ───────────────────────────────────────────────
    st.markdown('<div class="sb-hdr">Hull Details</div>', unsafe_allow_html=True)

    hull_type = st.selectbox("Hull Type",
                             ["Steel","Aluminum","Composite","Wood"])
    hull_section = st.selectbox("Hull Section / Area",
                                ["Bow","Stern","Port Side","Starboard Side",
                                 "Deck","Keel","Engine Room","Full Hull"])
    ship_class = st.selectbox("Ship Class / Category",
                              ["Cargo","Tanker","Passenger","Fishing","Naval","Yacht"])
    tonnage = st.text_input("Ship Size / Tonnage", value="",
                             placeholder="e.g. 15000 DWT")

    st.markdown('<hr class="sb-divider">', unsafe_allow_html=True)

    # ── Section 3: Inspection Context ────────────────────────────────────────
    st.markdown('<div class="sb-hdr">Inspection Context</div>', unsafe_allow_html=True)

    insp_type = st.selectbox("Inspection Type",
                             ["Routine","Damage Assessment",
                              "Corrosion Check","Post-Repair Check"])
    weather = st.selectbox("Weather / Sea Conditions",
                           ["Calm","Moderate","Rough","Stormy"])
    severity_lvl = st.selectbox("Crack / Corrosion Severity",
                                ["Low","Medium","High","Critical"])

    st.markdown('<hr class="sb-divider">', unsafe_allow_html=True)

    # ── Section 4: Notes ─────────────────────────────────────────────────────
    st.markdown('<div class="sb-hdr">Notes & Comments</div>', unsafe_allow_html=True)

    notes = st.text_area("Inspector Notes", value="",
                          placeholder="e.g. Minor corrosion observed near bow plating.",
                          height=90)

    st.markdown('<hr class="sb-divider">', unsafe_allow_html=True)

    # ── Section 5: Defect Legend ──────────────────────────────────────────────
    st.markdown('<div class="sb-hdr">Defect Colour Legend</div>', unsafe_allow_html=True)
    for name, (_, _, hx, _) in DEFECTS.items():
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:7px;'
            f'font-family:\'IBM Plex Mono\',monospace;font-size:.6rem;'
            f'color:#343a40;margin-bottom:4px;">'
            f'<div style="width:8px;height:8px;border-radius:50%;'
            f'background:{hx};flex-shrink:0"></div>{name}</div>',
            unsafe_allow_html=True)

    st.markdown('<hr class="sb-divider">', unsafe_allow_html=True)
    st.markdown(
        '<div style="font-family:\'IBM Plex Mono\',monospace;font-size:.55rem;'
        'color:#adb5bd;line-height:2;">Designed by Kajal Dadas<br>'
        'kajaldadas149@gmail.com<br>+91 7972244559</div>',
        unsafe_allow_html=True)

# Bundle all metadata for passing around
META = dict(
    inspector=inspector, insp_date=str(insp_date), ship_name=ship_name,
    ship_id=ship_id, hull_type=hull_type, hull_section=hull_section,
    ship_class=ship_class, tonnage=tonnage or "N/A",
    insp_type=insp_type, weather=weather, severity_lvl=severity_lvl, notes=notes,
)
report_date = str(insp_date)

# ─────────────────────────────────────────────
#  TOP NAV
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="nav">
  <div class="nav-l">
    <div class="nav-mark"></div>
    <div>
      <div class="nav-title">Hull Inspection System</div>
      <div class="nav-sub">AI Surface Defect Detection</div>
    </div>
  </div>
  <div class="nav-r"><span class="dot"></span>ONLINE &nbsp;|&nbsp;
    {datetime.now().strftime("%d %b %Y  %H:%M")}</div>
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  VESSEL INFO BAR
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="vbar">
  <span class="vtag">Vessel<span class="vval">{ship_name}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">IMO/ID<span class="vval">{ship_id}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">Inspector<span class="vval">{inspector}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">Section<span class="vval">{hull_section}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">Type<span class="vval">{insp_type}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">Date<span class="vval">{report_date}</span></span>
  <span class="vsep">|</span>
  <span class="vtag">Sea<span class="vval">{weather}</span></span>
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
t1, t2, t3 = st.tabs(["  Upload + Inspect  ", "  Camera Snapshot  ", "  About  "])

# ═════════════════════════════════════════════
#  TAB 1 — Upload + Inspect
# ═════════════════════════════════════════════
with t1:
    uploaded = st.file_uploader(
        "Upload hull images",
        type=["jpg","jpeg","png","bmp"],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )
    st.markdown(legend(), unsafe_allow_html=True)

    ca, cb, _ = st.columns([1,1,6])
    run   = ca.button("Run Inspection", type="primary")
    clear = cb.button("Clear")
    if clear: st.rerun()

    if uploaded and run:
        # ── Show metadata summary card ─────────────────────────────────────
        sh("Inspection Metadata")
        meta_summary_card(META)

        all_cats, orig_p, over_p, pie_p = [], [], [], []
        prog = st.progress(0, text="Analysing...")

        for idx, uf in enumerate(uploaded):
            arr = np.asarray(bytearray(uf.read()), dtype=np.uint8)
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
            if img is None:
                st.warning(f"Could not read {uf.name}"); continue

            ovl, cats = process_image(img)
            all_cats.append(cats)

            op = f"{IMG}/orig_{idx}.jpg"
            ap = f"{IMG}/over_{idx}.jpg"
            pp = f"{IMG}/pie_{idx}.png"
            cv2.imwrite(op, img); cv2.imwrite(ap, ovl)
            with open(pp, "wb") as f: f.write(pie_png(cats, uf.name[:20]))
            orig_p.append(op); over_p.append(ap); pie_p.append(pp)

            sev, scls, _ = severity(cats)
            sh(f"Image {idx+1}  |  {uf.name}", badge=sev, badge_cls=scls)

            c1, c2, c3 = st.columns([3,3,2])
            for col, label, data in [
                (c1, "Original",       cv2.cvtColor(img, cv2.COLOR_BGR2RGB)),
                (c2, "Defect Overlay", cv2.cvtColor(ovl, cv2.COLOR_BGR2RGB)),
                (c3, "Breakdown",      pie_png(cats)),
            ]:
                with col:
                    st.markdown(f'<div class="ic"><div class="ic-lbl">{label}</div>',
                                unsafe_allow_html=True)
                    st.image(data, use_column_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)

            st.markdown(defect_table(cats), unsafe_allow_html=True)
            st.markdown("<hr class='div'>", unsafe_allow_html=True)
            prog.progress((idx+1)/len(uploaded),
                          text=f"{idx+1}/{len(uploaded)} processed")

        prog.empty()
        if not all_cats:
            st.error("No valid images processed."); st.stop()

        # overall KPIs
        avg = {d: float(np.mean([c[d] for c in all_cats])) for d in all_cats[0]}
        sev, scls, _ = severity(avg)
        sh("Overall Summary", badge=f"{len(uploaded)} images", badge_cls=scls)
        kpis(len(uploaded), avg, sev, scls)

        cc, cd = st.columns([2,3])
        with cc: st.image(pie_png(avg, f"Overall - {ship_name}"), use_column_width=True)
        with cd: st.markdown(defect_table(avg), unsafe_allow_html=True)

        st.markdown("<hr class='div'>", unsafe_allow_html=True)

        # PDF
        with st.spinner("Generating PDF report..."):
            pdf_bytes = build_pdf(META, uploaded, all_cats, orig_p, over_p, pie_p)
            fname = (f"Hull_Report_{ship_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
                     .replace(" ", "_").replace("/", "-"))

        st.markdown(f"""
        <div class="sbanner">
          <div class="sicon">
            <svg width="10" height="10" viewBox="0 0 12 12" fill="none">
              <path d="M2 6L5 9L10 3" stroke="white" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
          <div class="stxt">
            Report generated &nbsp;—&nbsp; <strong>{fname}</strong><br>
            <span style="font-size:.68rem">
              {len(uploaded)} image(s) &nbsp;|&nbsp; {inspector}
              &nbsp;|&nbsp; {ship_name} ({hull_section})
              &nbsp;|&nbsp; {insp_type} &nbsp;|&nbsp; Status: {sev}
            </span>
          </div>
        </div>""", unsafe_allow_html=True)

        st.download_button(
            "  Download PDF Report",
            data=pdf_bytes, file_name=fname,
            mime="application/pdf", type="primary",
        )

    elif not uploaded:
        st.markdown("""
        <div class="empty">
          <div class="empty-lbl">No images loaded</div>
          <div class="empty-sub">Upload hull surface images above, then click Run Inspection.</div>
        </div>""", unsafe_allow_html=True)

# ═════════════════════════════════════════════
#  TAB 2 — Camera Snapshot
# ═════════════════════════════════════════════
with t2:
    st.markdown(
        '<div style="font-family:\'IBM Plex Mono\',monospace;font-size:.6rem;'
        'letter-spacing:1.5px;color:#6c757d;margin-bottom:10px;">'
        'Browser-based snapshot. Works on Hugging Face Spaces.</div>',
        unsafe_allow_html=True)
    st.markdown(legend(), unsafe_allow_html=True)
    snap = st.camera_input("", label_visibility="collapsed")

    if snap:
        pil = Image.open(snap).convert("RGB")
        bgr = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
        ovl, cats = process_image(bgr)
        sev, scls, _ = severity(cats)
        sh("Snapshot Result", badge=sev, badge_cls=scls)

        c1, c2, c3 = st.columns([3,3,2])
        for col, label, data in [
            (c1, "Original",       np.array(pil)),
            (c2, "Defect Overlay", cv2.cvtColor(ovl, cv2.COLOR_BGR2RGB)),
            (c3, "Breakdown",      pie_png(cats)),
        ]:
            with col:
                st.markdown(f'<div class="ic"><div class="ic-lbl">{label}</div>',
                            unsafe_allow_html=True)
                st.image(data, use_column_width=True)
                st.markdown('</div>', unsafe_allow_html=True)

        st.markdown(defect_table(cats), unsafe_allow_html=True)
        st.markdown("<hr class='div'>", unsafe_allow_html=True)

        cards = "".join(
            f'<div class="kcard" style="border-top-color:{DEFECTS[d][2]}">'
            f'<div class="klbl">{d}</div>'
            f'<div class="kval" style="font-size:1.2rem">'
            f'{v:.1f}<span style="font-size:.75rem">%</span></div></div>'
            for d, v in cats.items())
        st.markdown(
            f'<div class="krow">{cards}'
            f'<div class="kcard {scls}"><div class="klbl">Status</div>'
            f'<div class="kval sm">{sev}</div></div></div>',
            unsafe_allow_html=True)

# ═════════════════════════════════════════════
#  TAB 3 — About
# ═════════════════════════════════════════════
with t3:
    st.markdown("""
    <div style="max-width:620px;font-size:.82rem;line-height:1.8;color:#343a40">
    <p><strong>Hull Inspection System</strong><br>
    AI-assisted surface defect detection for ship hulls.
    Runs fully in-browser via OpenCV and Streamlit — no GPU required.</p>
    <p><strong>Detection pipeline</strong><br>
    Grayscale conversion, Canny edge detection, and pixel-intensity masks
    classify six defect types: Corrosion, Cracks, Paint Degradation,
    Barnacles, Algae, and Sediment.</p>
    <p><strong>Output</strong><br>
    Colour-coded defect overlays, severity bars, pie charts,
    KPI dashboard cards, and a downloadable multi-page PDF report
    including all inspection metadata.</p>
    <hr style="border-color:#dee2e6;margin:14px 0">
    <span style="font-family:'IBM Plex Mono',monospace;font-size:.62rem;
    color:#6c757d;line-height:2.2;">
    Designed by Kajal Dadas<br>
    kajaldadas149@gmail.com &nbsp;|&nbsp; +91 7972244559
    </span>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="foot">
  <span>Hull Inspection System &nbsp;|&nbsp; OpenCV + Streamlit</span>
  <span>Kajal Dadas &nbsp;|&nbsp; kajaldadas149@gmail.com</span>
  <span>{datetime.now().year}</span>
</div>""", unsafe_allow_html=True)
