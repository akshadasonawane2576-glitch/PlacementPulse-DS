import re
import streamlit as st

st.set_page_config(
    page_title="Resume Analyzer | PlacementPulse DS",
    page_icon="📄",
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
    background: #F8F5EF;
}

/* Main text */
.block-container h1,
.block-container h2,
.block-container h3,
.block-container p,
.block-container label,
.block-container [data-testid="stCaptionContainer"] {
    color: #26364D;
}

/* Resume hero */
.resume-hero {
    background: linear-gradient(115deg, #56366F 0%, #3D245B 65%, #D98978 100%);
    padding: 30px 36px;
    border-radius: 20px;
    margin-bottom: 26px;
    box-shadow: 0 8px 22px rgba(61, 36, 91, 0.15);
}

.resume-hero .eyebrow {
    color: #F5C5D8;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.resume-hero h1 {
    color: #FFFFFF !important;
    font-size: 2rem;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.resume-hero p {
    color: #FCEEF4 !important;
    font-size: 1rem;
    margin: 0;
    line-height: 1.6;
}

/* Resume text area */
div[data-testid="stTextArea"] textarea,
div[data-testid="stTextArea"] textarea:focus {
    background: #FFFFFF !important;
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    caret-color: #26364D !important;
    border: 1px solid #DCC9F0 !important;
    border-radius: 12px !important;
    opacity: 1 !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #82758E !important;
    -webkit-text-fill-color: #82758E !important;
    opacity: 1 !important;
}

/* Target Role selectbox */
div[data-testid="stSelectbox"] > div > div {
    background: #FFFFFF !important;
    border: 1px solid #DCC9F0 !important;
    border-radius: 10px !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] *,
div[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
}

div[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    fill: #26364D !important;
}

/* Dropdown options */
div[role="listbox"] {
    background: #FFFFFF !important;
}

div[role="option"],
div[role="option"] * {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
}

/* Analyze Resume button */
.stButton > button {
    background: linear-gradient(115deg, #D98978, #C87564) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #C87564 !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.5rem !important;
    font-weight: 700 !important;
    box-shadow: 0 5px 14px rgba(200, 117, 100, 0.20) !important;
    transition: all 0.2s ease-in-out;
}

.stButton > button:hover {
    background: #56366F !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #56366F !important;
    transform: translateY(-1px);
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #F2E9FA !important;
    border: 1px solid #DCC9F0 !important;
    border-left: 6px solid #D98978 !important;
    border-radius: 15px !important;
    padding: 20px !important;
    box-shadow: 0 5px 18px rgba(61, 36, 91, 0.08) !important;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div,
div[data-testid="stMetricValue"] p {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
    font-weight: 800 !important;
}

/* Section headings */
h2, h3 {
    color: #56366F !important;
    margin-top: 1.2rem;
}

/* Detected Skills box */
.detected-skills-box {
    background: #FCE8E4 !important;
    border: 1px solid #F3C9C0;
    border-left: 5px solid #D98978;
    border-radius: 12px;
    padding: 16px 20px;
    overflow-wrap: anywhere;
}

.detected-skills-box,
.detected-skills-box span {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    line-height: 1.7 !important;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
}

/* Suggestions text */
.block-container li,
.block-container li p {
    color: #26364D !important;
    -webkit-text-fill-color: #26364D !important;
    opacity: 1 !important;
}

/* Dividers */
hr {
    border-color: #E8DDF0;
}

/* ---------- SIDEBAR PAGE NAVIGATION ---------- */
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

/* Sidebar button text */
[data-testid="stSidebarNav"] a p,
[data-testid="stSidebarNav"] a span {
    color: #26364D !important;
}

/* Sidebar hover */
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

/* Resume Analyzer active button - special coral shade */
[data-testid="stSidebarNav"] a[aria-current="page"]:nth-child(9) {
    background: linear-gradient(135deg, #D98978 0%, #C87564 100%) !important;
    border-color: #C87564 !important;
    color: #FFFFFF !important;
    box-shadow: 0 5px 12px rgba(200, 117, 100, 0.25) !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="resume-hero">
    <div class="eyebrow">PlacementPulse DS · Resume Review</div>
    <h1>📄 Resume Analyzer</h1>
    <p>
        Review your resume content against common Data Analyst skills,
        keywords, and essential sections.
    </p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Check your resume content against common Data Analyst skills and keywords."
)

# ---------- SKILL KEYWORDS ----------
skill_keywords = [
    "Excel",
    "SQL",
    "Python",
    "Power BI",
    "Tableau",
    "Statistics",
    "Machine Learning",
    "Data Visualization",
    "Data Cleaning",
    "Dashboard",
    "Communication",
    "Problem Solving",
    "Project"
]

# ---------- RESUME INPUT ----------
resume_text = st.text_area(
    "Paste your resume text here",
    height=300,
    placeholder="Paste the text from your resume..."
)

target_role = st.selectbox(
    "Target role",
    ["Data Analyst", "Data Scientist", "Business Analyst"]
)

# ---------- ANALYZE RESUME ----------
if st.button("Analyze Resume", type="primary"):

    if not resume_text.strip():
        st.warning("Please paste your resume text first.")

    else:
        resume_lower = resume_text.lower()

        found_skills = [
            skill for skill in skill_keywords
            if skill.lower() in resume_lower
        ]

        missing_skills = [
            skill for skill in skill_keywords
            if skill.lower() not in resume_lower
        ]

        word_count = len(re.findall(r"\b[\w+#.]+\b", resume_text))

        section_names = [
            "education",
            "skills",
            "projects",
            "experience",
            "certifications"
        ]

        found_sections = [
            section.title()
            for section in section_names
            if section in resume_lower
        ]

        # ---------- SUMMARY METRICS ----------
        col1, col2, col3 = st.columns(3)

        col1.metric("Word Count", word_count)
        col2.metric("Skills Detected", len(found_skills))
        col3.metric("Sections Detected", len(found_sections))

        # ---------- DETECTED SKILLS ----------
        st.subheader("Detected Skills")

        if found_skills:
            st.markdown(
                f"""
                <div class="detected-skills-box">
                    <span>{", ".join(found_skills)}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.info("No skills from the checklist were detected.")

        # ---------- SKILLS TO CONSIDER ----------
        st.subheader("Skills to Consider")

        st.write(
            "These keywords may be relevant if you genuinely have these skills:"
        )

        st.write(
            ", ".join(missing_skills)
            if missing_skills
            else "No missing keywords detected."
        )

        # ---------- RESUME SECTION CHECK ----------
        st.subheader("Resume Section Check")

        if found_sections:
            st.write("Detected sections: " + ", ".join(found_sections))
        else:
            st.warning(
                "Common sections were not detected. Consider using clear headings "
                "such as Education, Skills, Projects, Experience, and Certifications."
            )

        # ---------- SUGGESTIONS ----------
        st.subheader("Suggestions")

        suggestions = []

        if word_count < 150:
            suggestions.append(
                "Your resume text is quite short. Add relevant project details "
                "and achievements if applicable."
            )

        elif word_count > 800:
            suggestions.append(
                "Consider making the resume more concise and focused on the target role."
            )

        if "projects" not in resume_lower:
            suggestions.append(
                "Add a Projects section with tools used and measurable outcomes."
            )

        if "education" not in resume_lower:
            suggestions.append(
                "Add a clearly labelled Education section."
            )

        if not found_skills:
            suggestions.append(
                "Include a Skills section listing tools you can genuinely use."
            )

        if suggestions:
            for suggestion in suggestions:
                st.write(f"- {suggestion}")

        else:
            st.success(
                "The basic content checks look good. Review spelling, formatting, "
                "and accuracy before applying."
            )

        st.caption(
            "This is a keyword and content checklist, not an ATS score or a guarantee "
            "of selection. Only include skills and experience you actually have."
        )