import streamlit as st

st.set_page_config(
    page_title="Skill Assessment | PlacementPulse DS",
    page_icon="📝",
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

    /* Remove extra space above the page */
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
    .assessment-hero {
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

    /* Assessment form shade */
div[data-testid="stForm"] {
    background: linear-gradient(135deg, #FFFFFF 0%, #F7F1FB 100%);
    border: 1px solid #E2D3EE;
    border-radius: 18px;
    padding: 24px;
    box-shadow: 0 8px 22px rgba(61, 36, 91, 0.09);
}

/* Individual question options */
div[data-testid="stRadio"] {
    background: linear-gradient(135deg, #F8F3FC 0%, #F0E6F7 100%);
    border: 1px solid #E2D3EE;
    border-radius: 12px;
    padding: 12px 16px;
    margin: 8px 0 20px 0;
    transition: all 0.2s ease;
}

div[data-testid="stRadio"]:hover {
    background: #EEE2F5;
    border-color: #CDB6DF;
}

div[data-testid="stRadio"] label {
    color: #26364D;
}

    div[data-testid="stRadio"] label {
        color: #26364D;
    }

    /* Submit button */
    div[data-testid="stFormSubmitButton"] > button {
        background: #654080;
        color: #FFFFFF;
        border: 1px solid #654080;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 700;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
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
""", unsafe_allow_html=True)

# ---------- PAGE HERO ----------
st.markdown("""
<div class="assessment-hero"><div class="hero-kicker">PLACEMENT READINESS · SKILL CHECK</div><h1 class="hero-title">📝 Skill Assessment</h1><p class="hero-description">Check your foundational knowledge in SQL, Python, Excel, and Data Analytics. Answer all questions to view your score and review the correct answers.</p></div>
""", unsafe_allow_html=True)

questions = [
    {
        "question": "Which SQL command is used to retrieve data from a table?",
        "options": ["GET", "SELECT", "OPEN", "FETCH ALL"],
        "answer": "SELECT"
    },
    {
        "question": "Which Python library is commonly used for data analysis?",
        "options": ["Pandas", "Turtle", "Tkinter", "Pygame"],
        "answer": "Pandas"
    },
    {
        "question": "Which chart is commonly used to compare categories?",
        "options": ["Line chart", "Bar chart", "Scatter plot", "Map"],
        "answer": "Bar chart"
    },
    {
        "question": "What does KPI stand for?",
        "options": [
            "Key Performance Indicator",
            "Known Process Input",
            "Key Program Instruction",
            "Knowledge Performance Index"
        ],
        "answer": "Key Performance Indicator"
    },
    {
        "question": "Which Excel function calculates the average?",
        "options": ["SUM()", "COUNT()", "AVERAGE()", "MAX()"],
        "answer": "AVERAGE()"
    }
]

st.markdown("### Assessment Questions")
st.caption("Select one answer for each question, then submit your assessment.")

with st.form("assessment_form"):
    responses = []

    for index, question in enumerate(questions):
        st.markdown(f"**Q{index + 1}. {question['question']}**")

        response = st.radio(
            "Choose one answer:",
            question["options"],
            key=f"question_{index}",
            index=None
        )

        responses.append(response)

    submitted = st.form_submit_button("Submit Assessment")

if submitted:
    unanswered = [
        i + 1
        for i, response in enumerate(responses)
        if response is None
    ]

    if unanswered:
        st.warning(
            "Please answer all questions. Unanswered question numbers: "
            + ", ".join(map(str, unanswered))
        )
    else:
        score = sum(
            response == question["answer"]
            for response, question in zip(responses, questions)
        )

        percentage = score / len(questions) * 100

        st.session_state["assessment_score"] = score
        st.session_state["assessment_percentage"] = percentage

        st.success(
            f"Your score: {score} / {len(questions)} ({percentage:.0f}%)"
        )

        if percentage >= 80:
            st.info("Great work! Your fundamentals look strong.")
        elif percentage >= 60:
            st.info("Good start. Revise the topics you missed and try again.")
        else:
            st.info("Keep practising. Review the basics and retake the assessment.")

        with st.expander("Review correct answers"):
            for index, question in enumerate(questions):
                st.write(f"**Q{index + 1}:** {question['answer']}")
                