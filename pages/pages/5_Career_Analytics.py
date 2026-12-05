import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Career Analytics | PlacementPulse DS",
    page_icon="📊",
    layout="wide"
)

# ---------- PLUM–CORAL THEME ----------
st.markdown("""
<style>
[data-testid="stHeader"] {
    height: 0;
    background: transparent;
}

.block-container {
    padding-top: 0rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}

.stApp {
    background: #F3F6FA;
}

/* Hero */
.pp-hero {
    background: linear-gradient(120deg, #3D245B 0%, #654080 58%, #8A5A78 100%);
    border-radius: 20px;
    padding: 30px 36px;
    margin-bottom: 26px;
}

.pp-kicker {
    color: #FFD0C4;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.pp-hero h1 {
    color: #FFFFFF;
    font-size: 32px;
    font-weight: 800;
    margin: 0 0 10px 0;
}

.pp-hero p {
    color: #F5EAF5;
    font-size: 15px;
    margin: 0;
}

/* Main page headings */
.block-container h2,
.block-container h3 {
    color: #2D183D !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

/* Main page recommendation text */
.block-container [data-testid="stMarkdownContainer"] p,
.block-container [data-testid="stMarkdownContainer"] li {
    color: #2D183D !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* Metric cards */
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

/* Alerts — dark box, white message text */
.block-container div[data-testid="stAlert"],
.block-container div[data-testid="stAlert"] p,
.block-container div[data-testid="stAlert"] span,
.block-container div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
.block-container div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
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
    <div class="pp-kicker">YOUR PROGRESS AT A GLANCE</div>
    <h1>📊 Career Analytics</h1>
    <p>Get a clear overview of your placement preparation progress and application journey.</p>
</div>
""", unsafe_allow_html=True)

# ---------- DATA ----------
assessment_score = st.session_state.get("assessment_score", 0)
assessment_percentage = st.session_state.get("assessment_percentage", 0)
applications = st.session_state.get("applications", [])

# ---------- OVERVIEW METRICS ----------
col1, col2, col3 = st.columns(3)

col1.metric("Latest Assessment", f"{assessment_score}/5")
col2.metric("Assessment Score", f"{assessment_percentage:.0f}%")
col3.metric("Applications Tracked", len(applications))

st.divider()

# ---------- ASSESSMENT READINESS ----------
st.subheader("Assessment Readiness")

if "assessment_percentage" in st.session_state:
    score_data = pd.DataFrame({
        "Assessment": ["Latest Assessment"],
        "Score (%)": [assessment_percentage]
    })

    fig = px.bar(
        score_data,
        x="Assessment",
        y="Score (%)",
        range_y=[0, 100],
        text="Score (%)",
        title="Latest Assessment Score",
        color_discrete_sequence=["#654080"]
    )

    fig.update_traces(
        texttemplate="%{text:.0f}%",
        textposition="outside"
    )

    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#352044"),
        title_font=dict(color="#3D245B"),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Complete the Skill Assessment to view your assessment analytics.")

# ---------- APPLICATION STATUS ANALYSIS ----------
st.subheader("Application Status Analysis")

if applications:
    application_df = pd.DataFrame(applications)

    status_counts = (
        application_df["Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Applications")
    )

    fig = px.pie(
        status_counts,
        names="Status",
        values="Applications",
        hole=0.45,
        title="Applications by Status",
        color_discrete_sequence=[
            "#654080",
            "#F28C75",
            "#8A5A78",
            "#B99ACD",
            "#D9CBE5"
        ]
    )

    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#352044"),
        title_font=dict(color="#3D245B"),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

    type_counts = (
        application_df["Type"]
        .value_counts()
        .rename_axis("Opportunity Type")
        .reset_index(name="Count")
    )

    type_fig = px.bar(
        type_counts,
        x="Opportunity Type",
        y="Count",
        text="Count",
        title="Jobs vs Internships",
        color_discrete_sequence=["#F28C75"]
    )

    type_fig.update_traces(textposition="outside")

    type_fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#352044"),
        title_font=dict(color="#3D245B"),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(type_fig, use_container_width=True)
else:
    st.info("Add applications in Placement Tracker to view application analytics.")

# ---------- PREPARATION RECOMMENDATIONS ----------
st.subheader("Preparation Recommendations")

if "assessment_percentage" not in st.session_state:
    st.write("- Complete your first skill assessment to establish a baseline.")
elif assessment_percentage < 60:
    st.write("- Revise foundational concepts and retake the assessment.")
elif assessment_percentage < 80:
    st.write("- Practise topic-based questions and strengthen weaker areas.")
else:
    st.write("- Your assessment score is strong. Continue interview practice and track applications.")

if not applications:
    st.write("- Add your job and internship applications to monitor progress.")
else:
    interview_count = sum(
        app.get("Status") == "Interview"
        for app in applications
    )

    if interview_count == 0:
        st.write("- Keep applying and practise interview questions regularly.")
    else:
        st.write(
            f"- You have {interview_count} interview-stage application(s). Keep preparing!"
        )