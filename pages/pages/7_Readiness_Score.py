import sys
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from readiness_engine import calculate_readiness

st.set_page_config(
    page_title="Readiness Score | PlacementPulse DS",
    page_icon="📈",
    layout="wide"
)

# ---------- PLUM & CORAL THEME ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

[data-testid="stHeader"] {
    height: 0;
    background: transparent;
}

.block-container {
    padding-top: 0.5rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F3F6FA;
}

/* Main text */
.block-container h1,
.block-container h2,
.block-container h3,
.block-container p,
.block-container label,
.block-container [data-testid="stCaptionContainer"] {
    color: #352044;
}

/* Hero */
.pp-hero {
    background: linear-gradient(115deg, #3D245B 0%, #654080 58%, #8A5A78 100%);
    padding: 28px 34px;
    border-radius: 20px;
    margin-bottom: 24px;
    box-shadow: 0 8px 22px rgba(61, 36, 91, 0.15);
}

.pp-hero .eyebrow {
    color: #FFD0C4;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.pp-hero h1 {
    color: #FFFFFF !important;
    font-size: 2rem;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.pp-hero p {
    color: #F5EAF5 !important;
    font-size: 1rem;
    margin: 0;
    line-height: 1.6;
}

/* Input area */
div[data-testid="stSlider"] {
    background: #FFFFFF;
    border: 1px solid #E7DDED;
    border-radius: 15px;
    padding: 18px 22px 10px 22px;
    margin-bottom: 14px;
}

/* Buttons */
.stButton > button {
    background: #F28C75;
    color: #FFFFFF;
    border: none;
    border-radius: 11px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
}

.stButton > button:hover {
    background: #DB624B;
    color: #FFFFFF;
    border: none;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #E9DDF2 !important;
    border: 1px solid #B99ACD !important;
    border-left: 6px solid #56366F !important;
    border-radius: 15px !important;
    padding: 20px !important;
    box-shadow: 0 5px 18px rgba(61, 36, 91, 0.12) !important;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div,
div[data-testid="stMetricValue"] p {
    color: #2D183D !important;
    opacity: 1 !important;
    font-weight: 800 !important;
}

/* Progress bar */
div[data-testid="stProgress"] > div {
    background: #E7DDED;
    border-radius: 10px;
}

div[data-testid="stProgress"] > div > div {
    background: #F28C75;
    border-radius: 10px;
}

/* Info box - white text */
div[data-testid="stAlert"],
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Section spacing */
h2, h3 {
    margin-top: 1.2rem;
}
/* Sidebar page navigation buttons */
[data-testid="stSidebarNav"] a {
    border: 1px solid transparent;
    border-radius: 12px;
    margin: 5px 0;
    padding: 10px 12px;
    color: #26364D !important;
    box-shadow: 0 3px 8px rgba(61, 36, 91, 0.06);
    transition: all 0.2s ease;
}

/* Different shades for each page button */
[data-testid="stSidebarNav"] a:nth-child(1) { background: #FCE8E4; border-color: #F3C9C0; }
[data-testid="stSidebarNav"] a:nth-child(2) { background: #E8F0FC; border-color: #C9D9F2; }
[data-testid="stSidebarNav"] a:nth-child(3) { background: #E8F5EC; border-color: #C7E5D0; }
[data-testid="stSidebarNav"] a:nth-child(4) { background: #FFF3D9; border-color: #F1DDAA; }
[data-testid="stSidebarNav"] a:nth-child(5) { background: #F2E9FA; border-color: #DCC9F0; }
[data-testid="stSidebarNav"] a:nth-child(6) { background: #E2F4F3; border-color: #BCE3E0; }
[data-testid="stSidebarNav"] a:nth-child(7) { background: #FBEAF2; border-color: #F0C9DA; }
[data-testid="stSidebarNav"] a:nth-child(8) { background: #EEF0F4; border-color: #D7DCE5; }
[data-testid="stSidebarNav"] a:nth-child(9) { background: #F7EEDC; border-color: #E8D8B8; }

/* Button text */
[data-testid="stSidebarNav"] a p,
[data-testid="stSidebarNav"] a span {
    color: #26364D !important;
}

/* Hover */
[data-testid="stSidebarNav"] a:hover {
    filter: brightness(0.96);
    transform: translateX(2px);
}

/* Selected page button */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: linear-gradient(135deg, #56366F 0%, #3D245B 100%) !important;
    border-color: #3D245B !important;
    color: #FFFFFF !important;
    box-shadow: 0 5px 12px rgba(61, 36, 91, 0.18);
}

[data-testid="stSidebarNav"] a[aria-current="page"] p,
[data-testid="stSidebarNav"] a[aria-current="page"] span {
    color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="pp-hero">
    <div class="eyebrow">PlacementPulse DS · Career Readiness</div>
    <h1>📈 Placement Readiness Score</h1>
    <p>
        Estimate your overall placement readiness using your assessment,
        skill gaps, and interview practice.
    </p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Enter your current percentages. This score is an estimate to help "
    "you identify what to improve."
)

# ---------- INPUTS ----------
assessment_score = st.slider(
    "Assessment score (%)",
    min_value=0,
    max_value=100,
    value=0
)

skill_gap = st.slider(
    "Required skills needing improvement (%)",
    min_value=0,
    max_value=100,
    value=0
)

interview_score = st.slider(
    "Interview practice score (%)",
    min_value=0,
    max_value=100,
    value=0
)

# ---------- CALCULATE READINESS ----------
if st.button("Calculate Readiness", type="primary"):
    result = calculate_readiness(
        assessment_percentage=assessment_score,
        skill_gap_percentage=skill_gap,
        interview_practice_score=interview_score
    )

    st.subheader("Your Readiness Report")

    col1, col2 = st.columns(2)

    col1.metric(
        "Overall Readiness",
        f"{result['overall_score']}%"
    )

    col2.metric(
        "Skill Readiness",
        f"{result['skill_readiness']}%"
    )

    st.progress(result["overall_score"] / 100)

    st.markdown(f"### {result['level']}")

    st.info(result["recommendation"])

    st.write(
        "Weighting: Assessment 40% · Skill Readiness 35% · "
        "Interview Practice 25%"
    )