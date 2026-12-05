import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Skill Gap Analyzer | PlacementPulse DS",
    page_icon="🎯",
    layout="wide"
)

# ---------- PLUM–CORAL THEME ----------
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

    h1, h2, h3 {
        color: #3D245B;
        font-weight: 750;
    }

    /* Reduce space above the page */
    [data-testid="stHeader"] {
        height: 0;
        background: transparent;
    }

    .block-container {
        padding-top: 0rem;
        padding-bottom: 2.5rem;
        max-width: 1450px;
    }

    /* Hero banner */
    .skill-hero {
        background: linear-gradient(120deg, #3D245B 0%, #654080 65%, #8A5A78 100%);
        padding: 30px 36px;
        border-radius: 20px;
        margin-bottom: 26px;
        box-shadow: 0 10px 25px rgba(61, 36, 91, 0.12);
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
        font-size: 32px;
        font-weight: 800;
        line-height: 1.2;
        margin: 0 0 10px 0;
    }

    .hero-description {
        color: #F5EAF5;
        font-size: 15px;
        line-height: 1.7;
        margin: 0;
    }

    /* Select boxes */
    div[data-testid="stSelectbox"] label {
        color: #3D245B;
        font-weight: 600;
    }

    div[data-testid="stSelectbox"] > div > div {
        border-radius: 10px;
    }

    /* High-contrast metric cards */
    div[data-testid="stMetric"] {
        background: #E9DDF2 !important;
        border: 1px solid #B99ACD !important;
        border-left: 6px solid #56366F !important;
        border-radius: 15px !important;
        padding: 20px !important;
        box-shadow: 0 5px 18px rgba(61, 36, 91, 0.12) !important;
    }

    div[data-testid="stMetric"] > div {
        background: transparent !important;
    }

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] label p,
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] p {
        color: #352044 !important;
        opacity: 1 !important;
        font-weight: 800 !important;
    }

    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] div,
    div[data-testid="stMetricValue"] p {
        color: #2D183D !important;
        opacity: 1 !important;
        font-weight: 800 !important;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #E7DDED;
        border-radius: 12px;
        overflow: hidden;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background: #654080;
        color: #FFFFFF;
        border: 1px solid #654080;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 700;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: #3D245B;
        color: #FFFFFF;
        border-color: #3D245B;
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

    /* Different shades for each page button */
    [data-testid="stSidebarNav"] a:nth-child(1) {
        background: #FCE8E4;
        border-color: #F3C9C0;
    }

    [data-testid="stSidebarNav"] a:nth-child(2) {
        background: #E8F0FC;
        border-color: #C9D9F2;
    }

    [data-testid="stSidebarNav"] a:nth-child(3) {
        background: #E8F5EC;
        border-color: #C7E5D0;
    }

    [data-testid="stSidebarNav"] a:nth-child(4) {
        background: #FFF3D9;
        border-color: #F1DDAA;
    }

    [data-testid="stSidebarNav"] a:nth-child(5) {
        background: #F2E9FA;
        border-color: #DCC9F0;
    }

    [data-testid="stSidebarNav"] a:nth-child(6) {
        background: #E2F4F3;
        border-color: #BCE3E0;
    }

    [data-testid="stSidebarNav"] a:nth-child(7) {
        background: #FBEAF2;
        border-color: #F0C9DA;
    }

    [data-testid="stSidebarNav"] a:nth-child(8) {
        background: #EEF0F4;
        border-color: #D7DCE5;
    }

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

# ---------- PAGE HERO ----------
st.markdown("""
<div class="skill-hero"><div class="hero-kicker">PLACEMENT READINESS · SKILL ANALYSIS</div><h1 class="hero-title">🎯 Skill Gap Analyzer</h1><p class="hero-description">Compare your current skills with the requirements of your target role and identify what to improve next.</p></div>
""", unsafe_allow_html=True)

skill_levels = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

required_skills = {
    "Data Analyst": {
        "Excel": "Intermediate",
        "SQL": "Intermediate",
        "Python": "Beginner",
        "Power BI": "Intermediate",
        "Statistics": "Intermediate"
    },
    "Data Scientist": {
        "Python": "Advanced",
        "SQL": "Intermediate",
        "Statistics": "Advanced",
        "Machine Learning": "Intermediate",
        "Data Visualization": "Intermediate"
    },
    "Business Analyst": {
        "Excel": "Advanced",
        "SQL": "Beginner",
        "Power BI": "Intermediate",
        "Communication": "Advanced",
        "Business Analysis": "Intermediate"
    }
}

st.markdown("### Select Your Career Goal")

target_role = st.selectbox(
    "Select your target role",
    list(required_skills.keys())
)

st.markdown("### Rate Your Current Skills")
st.caption("Choose the level that best describes your current knowledge.")

user_levels = {}

for skill, required_level in required_skills[target_role].items():
    user_levels[skill] = st.selectbox(
        f"{skill} · Required: {required_level}",
        ["Not Started", "Beginner", "Intermediate", "Advanced"],
        key=f"level_{skill}"
    )

if st.button("Analyze Skill Gap", type="primary"):
    results = []

    for skill, required_level in required_skills[target_role].items():
        current_level = user_levels[skill]

        current_score = skill_levels.get(current_level, 0)
        required_score = skill_levels[required_level]
        gap = max(required_score - current_score, 0)

        if gap == 0:
            status = "Ready"
            recommendation = "Maintain and practise this skill"
        elif gap == 1:
            status = "Small Gap"
            recommendation = "Revise concepts and complete a small project"
        else:
            status = "High Gap"
            recommendation = "Start with fundamentals and practise regularly"

        results.append({
            "Skill": skill,
            "Your Level": current_level,
            "Required Level": required_level,
            "Gap": gap,
            "Status": status,
            "Recommendation": recommendation
        })

    result_df = pd.DataFrame(results)

    ready_count = (result_df["Status"] == "Ready").sum()
    readiness = ready_count / len(result_df) * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Target Role", target_role)
    col2.metric("Skills Assessed", len(result_df))
    col3.metric("Skill Readiness", f"{readiness:.0f}%")

    st.markdown("### Your Skill Gap Report")
    st.dataframe(result_df, use_container_width=True, hide_index=True)

    gaps = result_df[result_df["Gap"] > 0]

    if gaps.empty:
        st.success("Excellent! Your selected skill levels meet the requirements for this role.")
    else:
        st.warning("Focus on these skills to improve your readiness:")
        for _, row in gaps.iterrows():
            st.write(f"**{row['Skill']}** — {row['Recommendation']}")

    st.download_button(
        "Download Skill Gap Report",
        data=result_df.to_csv(index=False).encode("utf-8"),
        file_name="placementpulse_skill_gap_report.csv",
        mime="text/csv"
    )