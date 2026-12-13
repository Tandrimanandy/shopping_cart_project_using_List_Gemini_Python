# ui_theme.py
# Visual theme for the Streamlit app: colours, moving glitter background,
# card styles, light/dark toggle and small HTML helpers.
# No shopping logic lives here.

import html

import streamlit as st

THEME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

:root {
  --pink: #FF1493;
  --hot: #FF69B4;
  --soft: #FFB6C1;
  --panel: #0F0F0F;
  --panel-2: #151515;
  --line: rgba(255, 20, 147, 0.28);
  --text: #F4F4F4;
  --muted: #A8A8A8;
}

html, body, .stApp {
  font-family: 'Inter', 'Segoe UI', Roboto, sans-serif;
}

.stApp {
  background: radial-gradient(ellipse at top, #1E0716 0%, #050505 55%, #000000 100%);
  color: var(--text);
}

header[data-testid="stHeader"] {
  background: transparent;
}

footer {
  visibility: hidden;
}

/* ---------- Moving glitter background ---------- */
.stApp::before,
.stApp::after {
  content: "";
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  left: 0;
  pointer-events: none;
  z-index: 0;
}

.stApp::before {
  background-image:
    radial-gradient(2px 2px at 20px 30px, #FF1493, transparent),
    radial-gradient(1.5px 1.5px at 120px 180px, #FF69B4, transparent),
    radial-gradient(2.5px 2.5px at 200px 90px, #FFB6C1, transparent),
    radial-gradient(1px 1px at 260px 260px, #FF1493, transparent),
    radial-gradient(1.5px 1.5px at 60px 200px, #FFFFFF, transparent),
    radial-gradient(1px 1px at 150px 40px, #FF69B4, transparent);
  background-size: 300px 300px;
  animation: glitterDriftA 28s linear infinite, glitterTwinkle 4s ease-in-out infinite;
}

.stApp::after {
  background-image:
    radial-gradient(3px 3px at 80px 120px, rgba(255, 20, 147, 0.85), transparent),
    radial-gradient(2px 2px at 300px 60px, rgba(255, 182, 193, 0.75), transparent),
    radial-gradient(2px 2px at 40px 280px, rgba(255, 105, 180, 0.8), transparent),
    radial-gradient(2.5px 2.5px at 340px 330px, rgba(255, 255, 255, 0.6), transparent);
  background-size: 420px 420px;
  animation: glitterDriftB 44s linear infinite, glitterTwinkle 6s ease-in-out infinite reverse;
}

[data-testid="stAppViewContainer"],
[data-testid="stSidebar"] {
  position: relative;
  z-index: 1;
}

@keyframes glitterDriftA {
  from { background-position: 0 0; }
  to { background-position: -300px -300px; }
}

@keyframes glitterDriftB {
  from { background-position: 0 0; }
  to { background-position: 420px -420px; }
}

@keyframes glitterTwinkle {
  0%, 100% { opacity: 0.35; }
  50% { opacity: 1; }
}

@keyframes sheen {
  0% { background-position: 100% 0; }
  100% { background-position: 0% 0; }
}

@keyframes sheenSweep {
  0% { left: -60%; }
  60%, 100% { left: 130%; }
}

@keyframes floatCard {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-5px); }
}

/* ---------- Typography ---------- */
h1, h2, h3, .kc-title, .kc-brand-name {
  font-family: 'Barlow Condensed', 'Arial Narrow', sans-serif;
}

.stApp h2, .stApp h3 {
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #FFFFFF;
  font-weight: 700;
}

.stApp h3 {
  border-left: 4px solid var(--pink);
  padding-left: 12px;
}

hr {
  border: 0 !important;
  height: 1px !important;
  background: linear-gradient(90deg, transparent, var(--pink), transparent) !important;
  margin: 1.6rem 0 !important;
}

/* ---------- Hero header ---------- */
.kc-hero {
  position: relative;
  overflow: hidden;
  padding: 22px 26px;
  margin-bottom: 12px;
  border: 1px solid var(--line);
  border-left: 4px solid var(--pink);
  border-radius: 4px;
  background: linear-gradient(90deg, rgba(255, 20, 147, 0.20), rgba(15, 15, 15, 0.9) 65%);
}

.kc-hero::after {
  content: "";
  position: absolute;
  top: 0;
  left: -60%;
  width: 40%;
  height: 100%;
  background: linear-gradient(100deg, transparent, rgba(255, 182, 193, 0.22), transparent);
  animation: sheenSweep 6s ease-in-out infinite;
}

.kc-eyebrow {
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  color: var(--hot);
}

.kc-title {
  font-size: 46px;
  font-weight: 700;
  line-height: 1.05;
  text-transform: uppercase;
  color: #FFFFFF;
  margin: 6px 0 4px;
}

.kc-title span {
  color: var(--pink);
  text-shadow: 0 0 18px rgba(255, 20, 147, 0.55);
}

.kc-sub {
  color: var(--muted);
  font-size: 15px;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
  background: #070707;
  border-right: 1px solid var(--line);
}

.kc-brand {
  padding: 14px 4px 10px;
  margin-bottom: 8px;
  border-bottom: 1px solid var(--line);
}

.kc-brand-name {
  font-size: 28px;
  font-weight: 700;
  line-height: 1;
  text-transform: uppercase;
  color: #FFFFFF;
}

.kc-brand-name span {
  color: var(--pink);
}

[data-testid="stSidebar"] [role="radiogroup"] > label {
  padding: 9px 12px;
  margin: 3px 0;
  border-left: 3px solid transparent;
  border-radius: 3px;
  transition: background 0.2s ease, border-color 0.2s ease;
}

[data-testid="stSidebar"] [role="radiogroup"] > label:hover {
  background: rgba(255, 20, 147, 0.08);
}

[data-testid="stSidebar"] [role="radiogroup"] > label:has(input:checked) {
  background: linear-gradient(90deg, rgba(255, 20, 147, 0.28), transparent);
  border-left-color: var(--pink);
}

/* ---------- Modern diamond bullets ---------- */
.kc-bullets {
  list-style: none;
  padding: 0;
  margin: 10px 0 16px;
}

.kc-bullets li {
  position: relative;
  padding: 7px 0 7px 26px;
  color: var(--text);
  line-height: 1.5;
}

.kc-bullets li::before {
  content: "";
  position: absolute;
  left: 4px;
  top: 14px;
  width: 8px;
  height: 8px;
  background: linear-gradient(135deg, var(--hot), var(--pink));
  transform: rotate(45deg);
  box-shadow: 0 0 10px rgba(255, 20, 147, 0.75);
}

/* ---------- Metric cards ---------- */
[data-testid="stMetric"] {
  background: linear-gradient(160deg, #141414, #0B0B0B);
  border: 1px solid var(--line);
  border-radius: 4px;
  padding: 16px 18px;
  animation: floatCard 7s ease-in-out infinite;
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

[data-testid="stMetric"]:hover {
  border-color: var(--hot);
  box-shadow: 0 0 24px rgba(255, 20, 147, 0.25);
}

[data-testid="stMetricLabel"] p {
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.14em;
  font-size: 12px !important;
}

[data-testid="stMetricValue"] {
  color: var(--soft);
  font-family: 'Barlow Condensed', sans-serif;
  font-weight: 700;
}

/* ---------- Panels, containers and forms (shimmering) ---------- */
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stForm"] {
  border: 1px solid var(--line) !important;
  border-radius: 4px !important;
  background: linear-gradient(115deg, #0E0E0E 0%, #0E0E0E 42%, rgba(255, 20, 147, 0.14) 50%, #0E0E0E 58%, #0E0E0E 100%);
  background-size: 250% 100%;
  animation: sheen 10s ease-in-out infinite;
}

/* ---------- Buttons ---------- */
.stButton > button,
[data-testid="stFormSubmitButton"] > button {
  background: #000000;
  color: var(--soft);
  border: 1px solid var(--pink);
  border-radius: 3px;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-weight: 600;
  padding: 0.55rem 1.2rem;
  transition: all 0.25s ease;
}

.stButton > button p,
[data-testid="stFormSubmitButton"] > button p {
  color: inherit;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
  background: var(--pink);
  color: #000000;
  border-color: var(--hot);
  box-shadow: 0 0 22px rgba(255, 20, 147, 0.55);
}

/* ---------- Inputs ---------- */
[data-baseweb="input"],
[data-baseweb="textarea"],
[data-baseweb="select"] > div {
  background-color: #0B0B0B !important;
  border: 1px solid rgba(255, 20, 147, 0.3) !important;
  border-radius: 3px !important;
}

[data-baseweb="input"]:focus-within,
[data-baseweb="textarea"]:focus-within,
[data-baseweb="select"] > div:focus-within {
  border-color: var(--pink) !important;
  box-shadow: 0 0 0 1px var(--pink), 0 0 14px rgba(255, 20, 147, 0.35) !important;
}

/* ---------- Alerts ---------- */
[data-testid="stAlert"] {
  background: rgba(14, 14, 14, 0.94) !important;
  border: 1px solid var(--line) !important;
  border-left: 4px solid var(--pink) !important;
  border-radius: 3px;
}

/* ---------- Cart item cards ---------- */
.kc-item {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.2fr;
  gap: 14px;
  align-items: center;
  padding: 14px 18px;
  margin-bottom: 10px;
  background: var(--panel-2);
  border: 1px solid var(--line);
  border-left: 3px solid var(--pink);
  border-radius: 4px;
  transition: border-color 0.25s ease, box-shadow 0.25s ease, transform 0.25s ease;
}

.kc-item:hover {
  border-color: var(--hot);
  box-shadow: 0 0 22px rgba(255, 20, 147, 0.22);
  transform: translateX(4px);
}

.kc-label {
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--muted);
}

.kc-value {
  font-size: 16px;
  font-weight: 600;
  color: #FFFFFF;
}

.kc-accent {
  color: var(--soft) !important;
}

/* ---------- Bill ---------- */
.kc-bill {
  background: #0B0B0B;
  border: 1px solid var(--line);
  border-top: 3px solid var(--pink);
  border-radius: 4px;
  padding: 18px 22px;
  margin-top: 8px;
}

.kc-bill-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px dashed rgba(255, 20, 147, 0.2);
  color: var(--text);
}

.kc-bill-total {
  display: flex;
  justify-content: space-between;
  margin-top: 10px;
  padding: 12px 14px;
  font-family: 'Barlow Condensed', sans-serif;
  font-size: 26px;
  font-weight: 700;
  text-transform: uppercase;
  color: #FFFFFF;
  background: linear-gradient(90deg, rgba(255, 20, 147, 0.35), rgba(255, 20, 147, 0.05));
  border-radius: 3px;
}

/* ---------- AI answers ---------- */
[data-testid="stMarkdownContainer"] h3 {
  text-transform: none;
  letter-spacing: 0;
  border-left: none;
  padding-left: 0;
  font-size: 1.2rem;
  color: var(--soft);
}

[data-testid="stMarkdownContainer"] strong {
  color: var(--soft);
}

[data-testid="stMarkdownContainer"] li::marker {
  color: var(--pink);
}

/* ---------- Sidebar text: white (dark mode) ---------- */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
  color: #FFFFFF !important;
  opacity: 1 !important;
}

/* ---------- Small screens ---------- */
@media (max-width: 768px) {
  .kc-item {
    grid-template-columns: 1fr 1fr;
  }
  .kc-title {
    font-size: 34px;
  }
}

/* ---------- Respect "reduce motion" settings ---------- */
@media (prefers-reduced-motion: reduce) {
  .stApp::before,
  .stApp::after,
  .kc-hero::after,
  [data-testid="stMetric"],
  [data-testid="stVerticalBlockBorderWrapper"],
  [data-testid="stForm"] {
    animation: none !important;
  }
}
"""

LIGHT_CSS = """
/* ---------- Light mode overrides ---------- */
.stApp {
  background: #F7F5F7 !important;
}

[data-testid="stSidebar"] {
  background: #FFFFFF !important;
}

header[data-testid="stHeader"] svg,
[data-testid="stToolbar"] svg {
  fill: #111111 !important;
  color: #111111 !important;
}

/* Text */
.stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3,
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
.kc-title, .kc-value, .kc-brand-name, .kc-bill-row, .kc-bill-total,
.kc-bullets li {
  color: #111111 !important;
}

/* Muted text */
.kc-label, .kc-sub,
.stApp [data-testid="stMetricLabel"] p,
.stApp [data-testid="stCaptionContainer"] p {
  color: #5C5C5C !important;
}

/* Deep pink accents */
.kc-accent, .kc-eyebrow, .kc-title span, .kc-brand-name span,
[data-testid="stMetricValue"],
[data-testid="stMarkdownContainer"] strong {
  color: #C2185B !important;
}

/* Cards and panels */
[data-testid="stMetric"],
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stForm"],
[data-testid="stAlert"],
.kc-item,
.kc-bill {
  background: #FFFFFF !important;
  border-color: rgba(194, 24, 91, 0.35) !important;
}

.kc-hero {
  background: linear-gradient(90deg, rgba(194, 24, 91, 0.12), #FFFFFF 65%) !important;
  border-color: rgba(194, 24, 91, 0.35) !important;
  border-left-color: #C2185B !important;
}

/* Buttons */
.stButton > button,
[data-testid="stFormSubmitButton"] > button {
  background: #FFFFFF !important;
  color: #C2185B !important;
}

.stButton > button p,
[data-testid="stFormSubmitButton"] > button p {
  color: #C2185B !important;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
  background: #C2185B !important;
  color: #FFFFFF !important;
}

.stButton > button:hover p,
[data-testid="stFormSubmitButton"] > button:hover p {
  color: #FFFFFF !important;
}

/* Inputs and dropdowns */
[data-baseweb="input"],
[data-baseweb="textarea"],
[data-baseweb="select"] > div {
  background-color: #FFFFFF !important;
}

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea,
[data-baseweb="select"] div {
  color: #111111 !important;
  -webkit-text-fill-color: #111111 !important;
}

[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
  background-color: #FFFFFF !important;
}

[data-baseweb="popover"] li,
[data-baseweb="menu"] li {
  color: #111111 !important;
}
"""


def _esc(value):
    return html.escape(str(value))


def apply_theme():
    """Adds the styling and the Light mode toggle. Call once, before the page content."""
    with st.sidebar:
        light_mode = st.toggle("Light mode", key="light_mode")

    css = THEME_CSS + (LIGHT_CSS if light_mode else "")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def hero(eyebrow, title, accent, subtitle):
    st.markdown(
        '<div class="kc-hero">'
        f'<div class="kc-eyebrow">{_esc(eyebrow)}</div>'
        f'<div class="kc-title">{_esc(title)} <span>{_esc(accent)}</span></div>'
        f'<div class="kc-sub">{_esc(subtitle)}</div>'
        "</div>",
        unsafe_allow_html=True,
    )


def sidebar_brand():
    st.sidebar.markdown(
        '<div class="kc-brand">'
        '<div class="kc-eyebrow">Gemini Powered</div>'
        '<div class="kc-brand-name">Cart <span>Console</span></div>'
        "</div>",
        unsafe_allow_html=True,
    )


def bullets(items):
    list_items = "".join(f"<li>{_esc(text)}</li>" for text in items)
    st.markdown(f'<ul class="kc-bullets">{list_items}</ul>', unsafe_allow_html=True)


def render_item(item):
    st.markdown(
        '<div class="kc-item">'
        f'<div><div class="kc-label">Product (ID {_esc(item[0])})</div>'
        f'<div class="kc-value">{_esc(item[1])}</div></div>'
        f'<div><div class="kc-label">Price</div>'
        f'<div class="kc-value">Rs. {item[2]:,.2f}</div></div>'
        f'<div><div class="kc-label">Quantity</div>'
        f'<div class="kc-value">{_esc(item[3])}</div></div>'
        f'<div><div class="kc-label">Amount</div>'
        f'<div class="kc-value kc-accent">Rs. {item[2] * item[3]:,.2f}</div></div>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_bill(subtotal, discount, tax, final_amount, tax_percentage=5):
    st.markdown(
        '<div class="kc-bill">'
        f'<div class="kc-bill-row"><span>Subtotal</span><span>Rs. {subtotal:,.2f}</span></div>'
        f'<div class="kc-bill-row"><span>Discount</span><span>- Rs. {discount:,.2f}</span></div>'
        f'<div class="kc-bill-row"><span>Tax ({tax_percentage}%)</span><span>Rs. {tax:,.2f}</span></div>'
        f'<div class="kc-bill-total"><span>Final Amount</span><span>Rs. {final_amount:,.2f}</span></div>'
        "</div>",
        unsafe_allow_html=True,
    )