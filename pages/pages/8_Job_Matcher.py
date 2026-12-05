import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Job Matcher | PlacementPulse DS",
    page_icon="🔎",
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

.block-container h1,
.block-container h2,
.block-container h3,
.block-container p,
.block-container label {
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

/* Form */
div[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E7DDED;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 5px 18px rgba(61, 36, 91, 0.07);
}

/* Text inputs */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: #FFFFFF !important;
    color: #2D183D !important;
    border: 1px solid #CDB9D8 !important;
    border-radius: 10px !important;
}

div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stTextArea"] textarea::placeholder {
    color: #796887 !important;
    opacity: 1 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: #F28C75;
    color: #FFFFFF;
    border: none;
    border-radius: 11px;
    padding: 0.65rem 1.2rem;
    font-weight: 700;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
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

/* Dataframe */
div[data-testid="stDataFrame"] {
    border: 1px solid #E7DDED;
    border-radius: 12px;
    overflow: hidden;
}

/* Alert boxes - white text */
div[data-testid="stAlert"],
div[data-testid="stAlert"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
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
    <div class="eyebrow">PlacementPulse DS · Career Matching</div>
    <h1>🔎 Job & Skill Matcher</h1>
    <p>
        Compare your skills with a job description and identify
        missing skills to focus on.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- AVAILABLE SKILLS ----------
available_skills = [
    "Excel",
    "SQL",
    "Python",
    "Power BI",
    "Tableau",
    "Statistics",
    "Machine Learning",
    "Data Visualization",
    "Communication",
    "Problem Solving",
    "Business Analysis"
]

# ---------- JOB MATCH FORM ----------
with st.form("job_match_form"):
    job_title = st.text_input(
        "Job title",
        placeholder="e.g. Junior Data Analyst"
    )

    job_description = st.text_area(
        "Paste the job description or required skills",
        placeholder="Paste the job description here..."
    )

    your_skills = st.multiselect(
        "Select your current skills",
        available_skills
    )

    submitted = st.form_submit_button(
        "Find My Match",
        type="primary"
    )

# ---------- MATCHING LOGIC ----------
if submitted:
    if not job_title.strip() or not job_description.strip():
        st.warning("Please enter both the job title and job description.")

    else:
        description = job_description.lower()

        matched_required = [
            skill for skill in available_skills
            if skill.lower() in description and skill in your_skills
        ]

        missing_required = [
            skill for skill in available_skills
            if skill.lower() in description and skill not in your_skills
        ]

        total_detected = len(matched_required) + len(missing_required)

        if total_detected == 0:
            st.info(
                "No skills from the built-in skill list were detected. "
                "Try including specific skills such as SQL, Excel, Python, or Power BI."
            )

        else:
            match_percentage = len(matched_required) / total_detected * 100

            st.subheader("Your Match Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Role", job_title)
            col2.metric("Skills Matched", len(matched_required))
            col3.metric("Skill Match", f"{match_percentage:.0f}%")

            st.progress(match_percentage / 100)

            if matched_required:
                st.success(
                    "Skills you already have: "
                    + ", ".join(matched_required)
                )

            if missing_required:
                st.warning(
                    "Skills to improve: "
                    + ", ".join(missing_required)
                )

            if not missing_required:
                st.success(
                    "All detected required skills are in your selected skill list!"
                )

            report = pd.DataFrame({
                "Required Skill": matched_required + missing_required,
                "Status": (
                    ["Matched"] * len(matched_required)
                    + ["Needs Improvement"] * len(missing_required)
                )
            })

            st.subheader("Skill Match Report")

            st.dataframe(
                report,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Match Report",
                data=report.to_csv(index=False).encode("utf-8"),
                file_name="placementpulse_job_match.csv",
                mime="text/csv"
            )