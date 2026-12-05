import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Placement Tracker | PlacementPulse DS",
    page_icon="📌",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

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
    color: #FFFFFF;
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

/* Section headings */
h2, h3 {
    color: #3D245B !important;
    font-weight: 800 !important;
}

/* Form labels: darker and clearer */
div[data-testid="stTextInput"] label,
div[data-testid="stTextArea"] label,
div[data-testid="stDateInput"] label,
div[data-testid="stSelectbox"] label,
div[data-testid="stForm"] label,
div[data-testid="stForm"] label p {
    color: #2D183D !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* Form and content containers */
div[data-testid="stForm"],
div[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #E7DDED;
    border-radius: 16px;
    padding: 20px;
}

/* Inputs */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stDateInput"] input {
    background: #FFFFFF !important;
    border: 1px solid #D9CBE5 !important;
    border-radius: 10px !important;
    color: #352044 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border: 1px solid #D9CBE5 !important;
    border-radius: 10px !important;
    color: #352044 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    border-radius: 10px !important;
    font-weight: 700 !important;
    transition: 0.2s ease;
}

.stFormSubmitButton button,
.stDownloadButton button {
    background: #56366F !important;
    color: #FFFFFF !important;
    border: 1px solid #56366F !important;
}

.stButton button {
    background: #FFFFFF !important;
    color: #56366F !important;
    border: 1px solid #B99ACD !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    border-color: #F28C75 !important;
    color: #F28C75 !important;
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

/* Dataframe */
div[data-testid="stDataFrame"] {
    padding: 8px;
}

/* Alerts */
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

st.markdown("""
<div class="pp-hero">
    <div class="pp-kicker">PLACEMENT JOURNEY</div>
    <h1>📌 Placement Tracker</h1>
    <p>Keep your job and internship applications organized, track progress, and stay ready for your next opportunity.</p>
</div>
""", unsafe_allow_html=True)

if "applications" not in st.session_state:
    st.session_state["applications"] = []

with st.form("add_application_form", clear_on_submit=True):
    st.subheader("Add an Application")

    col1, col2 = st.columns(2)

    with col1:
        company = st.text_input("Company name")
        role = st.text_input("Job / Internship role")
        application_date = st.date_input("Application date", value=date.today())

    with col2:
        status = st.selectbox(
            "Application status",
            ["Applied", "Shortlisted", "Interview", "Selected", "Rejected"]
        )
        job_type = st.selectbox("Opportunity type", ["Job", "Internship"])
        job_link = st.text_input("Application link (optional)")

    notes = st.text_area("Notes (optional)")
    submitted = st.form_submit_button("Add Application", type="primary")

if submitted:
    if not company.strip() or not role.strip():
        st.warning("Please enter both company name and role.")
    else:
        st.session_state["applications"].append({
            "Company": company.strip(),
            "Role": role.strip(),
            "Type": job_type,
            "Applied On": application_date,
            "Status": status,
            "Link": job_link.strip(),
            "Notes": notes.strip()
        })
        st.success("Application added to your tracker.")

applications = st.session_state["applications"]

st.subheader("Application Overview")

if applications:
    df = pd.DataFrame(applications)

    total = len(df)
    active = df["Status"].isin(["Applied", "Shortlisted", "Interview"]).sum()
    interviews = (df["Status"] == "Interview").sum()
    selected = (df["Status"] == "Selected").sum()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Applications", total)
    col2.metric("Active Applications", int(active))
    col3.metric("Interviews", int(interviews))
    col4.metric("Selected", int(selected))

    st.subheader("Your Applications")
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.download_button(
        "Download Applications (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="placementpulse_applications.csv",
        mime="text/csv"
    )

    if st.button("Clear All Applications"):
        st.session_state["applications"] = []
        st.rerun()
else:
    st.info("No applications added yet. Use the form above to start tracking.")