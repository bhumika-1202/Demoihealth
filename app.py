# app.py
# Streamlit landing page mock inspired by ihealthwellness.org screenshot/theme
# Run: streamlit run app.py

import streamlit as st
import base64
from pathlib import Path

st.set_page_config(page_title="iHealth & Wellness – Demo", layout="wide")

# -------------------------
# Helpers
# -------------------------
def b64_image(path: str) -> str:
    p = Path(path)
    if not p.exists():
        return ""
    return base64.b64encode(p.read_bytes()).decode()

def css_bg_hero(bg_left="#0B2A63", bg_right="#365D9D"):
    # Gradient hero background similar to screenshot
    return f"""
    <style>
      :root {{
        --navText: rgba(255,255,255,0.92);
        --mutedText: rgba(255,255,255,0.78);
        --cardBg: rgba(255,255,255,0.92);
        --primary: #1E73FF;
        --primaryDark: #0D4DB6;
        --deep: #0B1F4A;
      }}

      /* Remove Streamlit default padding top gap */
      section.main > div {{
        padding-top: 0rem;
      }}

      /* Hide Streamlit chrome */
      header[data-testid="stHeader"] {{ display: none; }}
      .stApp {{
        background: linear-gradient(90deg, {bg_left} 0%, {bg_right} 100%);
      }}

      /* Navbar */
      .nav {{
        display:flex;
        align-items:center;
        justify-content:space-between;
        padding: 18px 42px;
      }}
      .brand {{
        display:flex;
        gap:12px;
        align-items:center;
      }}
      .brand img {{
        width:40px; height:40px;
      }}
      .brand .name {{
        color: var(--navText);
        font-weight: 700;
        letter-spacing: 0.2px;
        line-height: 1.1;
      }}
      .brand .sub {{
        color: var(--mutedText);
        font-size: 12px;
        margin-top: 2px;
      }}

      .navlinks {{
        display:flex;
        gap: 26px;
        align-items:center;
        color: var(--navText);
        font-weight: 600;
      }}
      .navlinks .dd {{
        opacity: 0.92;
      }}

      .navcta {{
        display:flex;
        gap: 16px;
        align-items:center;
      }}
      .btn {{
        border-radius: 10px;
        padding: 10px 16px;
        font-weight: 700;
        text-decoration:none;
        display:inline-block;
      }}
      .btn-outline {{
        border: 1px solid rgba(255,255,255,0.35);
        color: var(--navText);
        background: rgba(255,255,255,0.06);
      }}
      .btn-white {{
        background: rgba(255,255,255,0.92);
        color: var(--deep);
      }}

      /* Hero */
      .hero {{
        display:grid;
        grid-template-columns: 1.05fr 1fr;
        gap: 24px;
        padding: 10px 42px 0px 42px;
        align-items:center;
      }}
      .hero-left {{
        display:flex;
        justify-content:center;
        align-items:center;
        min-height: 420px;
      }}
      .hero-left .imgwrap {{
        width: min(520px, 100%);
        border-radius: 18px;
        overflow:hidden;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.18);
      }}
      .hero-left img {{
        width:100%;
        display:block;
      }}
      .hero-right h1 {{
        color: white;
        font-size: 64px;
        line-height: 1.05;
        margin: 0 0 14px 0;
        font-weight: 800;
        letter-spacing: -0.6px;
      }}
      .hero-right p {{
        color: var(--mutedText);
        font-size: 20px;
        line-height: 1.6;
        margin: 0 0 20px 0;
        max-width: 640px;
      }}
      .learn {{
        display:inline-block;
        background: var(--primary);
        color: white;
        border-radius: 10px;
        padding: 12px 18px;
        font-weight: 800;
        text-decoration:none;
      }}
      .learn:hover {{ background: var(--primaryDark); }}

      /* Search Card */
      .search-card {{
        margin: 20px 42px 26px 42px;
        background: var(--cardBg);
        border-radius: 28px;
        padding: 18px 22px 16px 22px;
        box-shadow: 0 18px 45px rgba(0,0,0,0.22);
        border: 1px solid rgba(255,255,255,0.65);
      }}
      .search-title {{
        display:flex;
        align-items:center;
        gap: 10px;
        color: #153A7A;
        font-size: 42px;
        font-weight: 800;
        margin: 6px 0 8px 0;
        letter-spacing: -0.3px;
      }}
      .search-sub {{
        color: rgba(21,58,122,0.65);
        margin-top: -6px;
        margin-bottom: 10px;
        font-size: 14px;
      }}

      /* Make Streamlit inputs look closer to screenshot */
      div[data-testid="stSelectbox"] > div {{
        background: white;
        border-radius: 12px;
        border: 1px solid rgba(0,0,0,0.10);
      }}
      div[data-testid="stSelectbox"] label {{
        color: rgba(21,58,122,0.65) !important;
        font-weight: 700 !important;
      }}

      /* Footer quick links */
      .footer {{
        display:flex;
        justify-content:flex-end;
        padding: 0px 42px 18px 42px;
        color: rgba(255,255,255,0.75);
        font-size: 14px;
      }}

      /* Mobile */
      @media (max-width: 980px) {{
        .hero {{
          grid-template-columns: 1fr;
          padding: 10px 18px 0px 18px;
        }}
        .nav {{ padding: 14px 18px; }}
        .search-card {{ margin: 14px 18px 22px 18px; }}
        .hero-right h1 {{ font-size: 44px; }}
      }}
    </style>
    """

# -------------------------
# Assets (optional)
# -------------------------
# Put these files next to app.py if you have them.
# If you don't, it still renders with placeholders.
logo_b64 = b64_image("logo.png")          # optional
hero_b64 = b64_image("hero.png")          # optional (doctor/family photo)
# If you want to use your screenshot as the hero image temporarily:
# hero_b64 = b64_image("landing_screenshot.png")

st.markdown(css_bg_hero(), unsafe_allow_html=True)

# -------------------------
# NAVBAR
# -------------------------
logo_html = (
    f'<img src="data:image/png;base64,{logo_b64}" />'
    if logo_b64
    else '<div style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,0.18);border:1px solid rgba(255,255,255,0.25);"></div>'
)

st.markdown(
    f"""
    <div class="nav">
      <div class="brand">
        {logo_html}
        <div>
          <div class="name">iHealth and Wellness</div>
          <div class="sub">Foundation, Inc.</div>
        </div>
      </div>

      <div class="navlinks">
        <div class="dd">About Us ▾</div>
        <div class="dd">Research ▾</div>
        <div class="dd">Ways to Give ▾</div>
      </div>

      <div class="navcta">
        <a class="btn btn-white" href="#" onclick="return false;">DONATE NOW</a>
        <a class="btn btn-outline" href="#" onclick="return false;">Sign In →</a>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# HERO
# -------------------------
hero_img_html = (
    f'<img src="data:image/png;base64,{hero_b64}" />'
    if hero_b64
    else """
      <div style="padding:26px;color:rgba(255,255,255,0.82);font-weight:700;">
        Add <code>hero.png</code> next to <code>app.py</code> (doctor/family image) to match your website.
      </div>
    """
)

st.markdown(
    f"""
    <div class="hero">
      <div class="hero-left">
        <div class="imgwrap">
          {hero_img_html}
        </div>
      </div>

      <div class="hero-right">
        <h1>Live better. Be well.</h1>
        <p>
          At iHealth and Wellness Foundation Inc, we believe that managing
          complex conditions should be simpler for everyone.
        </p>
        <a class="learn" href="#" onclick="return false;">LEARN MORE</a>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# SEARCH CARD (Streamlit inputs for real interaction)
# -------------------------
st.markdown(
    """
    <div class="search-card">
      <div class="search-title">👥 Thousands of providers in one place</div>
      <div class="search-sub">Search across disease, specialty, and location.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Place Streamlit inputs "on top of" the card area
# (We keep the card background via HTML, and the inputs follow immediately.)
c1, c2, c3, c4 = st.columns([1.3, 1.2, 1.0, 0.7], gap="large")

with c1:
    disease = st.selectbox(
        "Disease",
        ["Neurofibromatosis", "Diabetes", "Cancer", "Heart Disease", "Autoimmune Disorder"],
        index=0,
    )
with c2:
    specialty = st.selectbox(
        "Specialties",
        ["Specialties", "Neurology", "Oncology", "Endocrinology", "Cardiology", "Primary Care"],
        index=0,
    )
with c3:
    state = st.selectbox(
        "State",
        ["State", "WA", "CA", "TX", "NY", "FL", "IL"],
        index=0,
    )
with c4:
    st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
    search = st.button("SEARCH", use_container_width=True)

# Subtle spacing + footer micro-links
st.markdown(
    """
    <div class="footer">
      Open Camera, Scan Code, Give Now!
    </div>
    """,
    unsafe_allow_html=True,
)

# Demo behavior
if search:
    st.success(f"Demo search: Disease={disease} | Specialty={specialty} | State={state}")
    st.info("This is a mock. In the real product, you'd route to a results page or call an API.")
