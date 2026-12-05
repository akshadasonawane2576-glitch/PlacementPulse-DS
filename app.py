import streamlit as st
from database.database import initialize_database

st.set_page_config(
    page_title="PlacementPulse DS | Placement Readiness",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# ---------- PLUM & CORAL THEME ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #F3F6FA;
        color: #26364D;
    }

    [data-testid="stSidebar"] {
        background: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }

    [data-testid="stSidebar"] * {
        color: #26364D;
    }

    h1, h2, h3 {
        color: #172B4D;
        font-weight: 700;
    }

    /* Reduce empty space above the page */
    .block-container {
        padding-top: 0.5rem;
        padding-bottom: 2.5rem;
        max-width: 1450px;
    }

    [data-testid="stHeader"] {
        height: 1.5rem;
        background: transparent;
    }

    /* Hero banner */
    .hero {
        background: linear-gradient(120deg, #3D245B 0%, #654080 65%, #8A5A78 100%);
        padding: 34px 40px;
        border-radius: 22px;
        margin-bottom: 28px;
        box-shadow: 0 12px 28px rgba(61, 36, 91, 0.13);
    }

    .hero-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 20px;
    }

    .hero-logo {
        width: 50px;
        height: 50px;
        border-radius: 15px;
        background: #F28C75;
        color: #3D245B;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 26px;
        flex-shrink: 0;
    }

    .hero-brand-name {
        color: #FFFFFF;
        font-size: 18px;
        font-weight: 800;
    }

    .hero-kicker {
        color: #FFD0C4;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .hero-title {
        color: #FFFFFF !important;
        font-size: 36px;
        font-weight: 800;
        line-height: 1.2;
        margin: 0 0 12px 0;
    }

    .hero-description {
        color: #F5EAF5;
        font-size: 15px;
        line-height: 1.7;
        max-width: 780px;
        margin: 0;
    }

    /* Section headings */
    .section-heading {
        color: #3D245B;
        font-size: 23px;
        font-weight: 750;
        margin: 26px 0 6px 0;
    }

    .section-caption {
        color: #718198;
        font-size: 14px;
        margin-bottom: 20px;
    }

    /* Feature cards */
    .feature-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #F5EFFA 100%);
    border: 1px solid #E2D3EE;
    border-left: 5px solid #8A5A78;
    border-radius: 16px;
    padding: 22px;
    min-height: 180px;
    margin-bottom: 24px;
    box-shadow: 0 8px 22px rgba(61, 36, 91, 0.12);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(61, 36, 91, 0.18);
}
    .feature-icon {
        font-size: 26px;
        margin-bottom: 12px;
    }

    .feature-card h3 {
        color: #56366F;
        font-size: 17px;
        margin: 0 0 9px 0;
    }

    .feature-card p {
        color: #718198;
        font-size: 13px;
        line-height: 1.65;
        margin: 0;
    }

    .footer-note {
        text-align: center;
        color: #8290A3;
        font-size: 12px;
        padding-top: 22px;
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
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

/* Button 1 */
[data-testid="stSidebarNav"] a:nth-child(1) {
    background: #FCE8E4;
    border-color: #F3C9C0;
}

/* Button 2 */
[data-testid="stSidebarNav"] a:nth-child(2) {
    background: #E8F0FC;
    border-color: #C9D9F2;
}

/* Button 3 */
[data-testid="stSidebarNav"] a:nth-child(3) {
    background: #E8F5EC;
    border-color: #C7E5D0;
}

/* Button 4 */
[data-testid="stSidebarNav"] a:nth-child(4) {
    background: #FFF3D9;
    border-color: #F1DDAA;
}

/* Button 5 */
[data-testid="stSidebarNav"] a:nth-child(5) {
    background: #F2E9FA;
    border-color: #DCC9F0;
}

/* Button 6 */
[data-testid="stSidebarNav"] a:nth-child(6) {
    background: #E2F4F3;
    border-color: #BCE3E0;
}

/* Button 7 */
[data-testid="stSidebarNav"] a:nth-child(7) {
    background: #FBEAF2;
    border-color: #F0C9DA;
}

/* Button 8 */
[data-testid="stSidebarNav"] a:nth-child(8) {
    background: #EEF0F4;
    border-color: #D7DCE5;
}

/* Button 9 */
[data-testid="stSidebarNav"] a:nth-child(9) {
    background: #F7EEDC;
    border-color: #E8D8B8;
}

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


# ---------- SIDEBAR BRANDING ----------
with st.sidebar:
    st.markdown("""
    <div style="padding: 12px 4px 22px 4px;">
        <div style="font-size:12px; color:#8A5A78; font-weight:700; letter-spacing:1.4px;">
            PLACEMENT PLATFORM
        </div>
        <div style="font-size:23px; color:#3D245B; font-weight:800; margin-top:6px;">
            PlacementPulse <span style="color:#F28C75;">DS</span>
        </div>
        <div style="font-size:12px; color:#8290A3; margin-top:5px;">
            Your career-readiness companion
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("Use the pages above to explore your placement tools.")


# ---------- HOME PAGE HERO ----------
st.markdown("""
<div class="hero"><div class="hero-brand"><div class="hero-logo">🎯</div><div class="hero-brand-name">PlacementPulse DS</div></div><div class="hero-kicker">Your Career. Your Next Step.</div><h1 class="hero-title">Welcome to PlacementPulse DS</h1><p class="hero-description">Build confidence for your placement journey. Assess your skills, discover improvement areas, practice interviews, and track your readiness for Data Analyst and Data Science opportunities.</p></div>
""", unsafe_allow_html=True)


# ---------- TOOLKIT HEADING ----------
st.markdown(
    '<div class="section-heading">Your Placement Toolkit</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Everything you need to prepare, practice, and track your progress.</div>',
    unsafe_allow_html=True
)


# ---------- TOOLKIT CARDS ----------
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Assess Your Skills</h3>
        <p>Test your current knowledge and understand your strengths through skill assessments.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧭</div>
        <h3>Find Your Skill Gaps</h3>
        <p>Compare your current skills with career-role requirements and identify what to improve.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🎤</div>
        <h3>Practice Interviews</h3>
        <p>Prepare for interviews with practice questions and beginner-friendly guidance.</p>
    </div>
    """, unsafe_allow_html=True)


col4, col5, col6 = st.columns(3, gap="medium")

with col4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📌</div>
        <h3>Track Applications</h3>
        <p>Keep your job and internship applications organized and monitor their status.</p>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <h3>AI Placement Coach</h3>
        <p>Get practical guidance for your placement preparation and career questions.</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📈</div>
        <h3>Monitor Readiness</h3>
        <p>Review your preparation progress and focus on the next steps toward your goals.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------- FOOTER ----------
st.markdown("""
<div class="footer-note">
    PLACEMENTPULSE DS · Placement Readiness & Career Intelligence
</div>
""", unsafe_allow_html=True)