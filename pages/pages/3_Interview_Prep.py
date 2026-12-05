import streamlit as st
import random

st.set_page_config(
    page_title="Interview Prep | PlacementPulse DS",
    page_icon="🎤",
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
    .interview-hero {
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

    /* Topic selector */
    div[data-testid="stSelectbox"] label {
        color: #3D245B;
        font-weight: 700;
    }

    div[data-testid="stSelectbox"] > div > div {
        border-radius: 10px;
    }

    /* Practice question card */
    .question-card {
        background: #FFFFFF;
        border: 1px solid #D8C6E5;
        border-left: 6px solid #654080;
        border-radius: 16px;
        padding: 22px 26px;
        margin: 12px 0 22px 0;
        box-shadow: 0 5px 18px rgba(61, 36, 91, 0.07);
    }

    .question-label {
        color: #8A5A78;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .question-text {
        color: #352044;
        font-size: 20px;
        font-weight: 700;
        line-height: 1.5;
        margin: 0;
    }

    /* Answer box */
    div[data-testid="stTextArea"] label {
        color: #3D245B;
        font-weight: 700;
    }

    div[data-testid="stTextArea"] textarea {
        background: #FFFFFF;
        color: #26364D;
        border: 1px solid #D8C6E5;
        border-radius: 12px;
    }

    div[data-testid="stTextArea"] textarea:focus {
        border-color: #654080;
        box-shadow: 0 0 0 1px #654080;
    }

    /* Buttons */
    .stButton > button {
        background: #654080;
        color: #FFFFFF;
        border: 1px solid #654080;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 700;
    }

    .stButton > button:hover {
        background: #3D245B;
        color: #FFFFFF;
        border-color: #3D245B;
    }

    /* Sample answer expander */
    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #D8C6E5;
        border-radius: 12px;
    }

    div[data-testid="stExpander"] summary {
        color: #3D245B;
        font-weight: 700;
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

[data-testid="stSidebarNav"] a:nth-child(1) { background: #FCE8E4; border-color: #F3C9C0; }
[data-testid="stSidebarNav"] a:nth-child(2) { background: #E8F0FC; border-color: #C9D9F2; }
[data-testid="stSidebarNav"] a:nth-child(3) { background: #E8F5EC; border-color: #C7E5D0; }
[data-testid="stSidebarNav"] a:nth-child(4) { background: #FFF3D9; border-color: #F1DDAA; }
[data-testid="stSidebarNav"] a:nth-child(5) { background: #F2E9FA; border-color: #DCC9F0; }
[data-testid="stSidebarNav"] a:nth-child(6) { background: #E2F4F3; border-color: #BCE3E0; }
[data-testid="stSidebarNav"] a:nth-child(7) { background: #FBEAF2; border-color: #F0C9DA; }
[data-testid="stSidebarNav"] a:nth-child(8) { background: #EEF0F4; border-color: #D7DCE5; }
[data-testid="stSidebarNav"] a:nth-child(9) { background: #F7EEDC; border-color: #E8D8B8; }

[data-testid="stSidebarNav"] a p,
[data-testid="stSidebarNav"] a span {
    color: #26364D !important;
}

[data-testid="stSidebarNav"] a:hover {
    filter: brightness(0.96);
    transform: translateX(2px);
}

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
<div class="interview-hero"><div class="hero-kicker">PLACEMENT READINESS · INTERVIEW PRACTICE</div><h1 class="hero-title">🎤 Interview Preparation</h1><p class="hero-description">Practise common Data Analytics interview questions, write your answer, and compare it with a sample response.</p></div>
""", unsafe_allow_html=True)

question_bank = {
    "SQL": [
        {
            "question": "What is the difference between WHERE and HAVING?",
            "answer": "WHERE filters rows before grouping. HAVING filters grouped results after GROUP BY."
        },
        {
            "question": "What is a JOIN in SQL?",
            "answer": "A JOIN combines rows from two or more tables using a related column."
        },
        {
            "question": "What is the purpose of GROUP BY?",
            "answer": "GROUP BY groups rows with the same values so aggregate functions can be applied to each group."
        }
    ],
    "Python": [
        {
            "question": "What is a Python list?",
            "answer": "A list is an ordered, mutable collection that can store multiple items."
        },
        {
            "question": "What is a Pandas DataFrame?",
            "answer": "A DataFrame is a two-dimensional tabular data structure with labeled rows and columns."
        },
        {
            "question": "How can you handle missing values in Pandas?",
            "answer": "You can identify them with isna(), remove them with dropna(), or fill them with fillna()."
        }
    ],
    "Excel": [
        {
            "question": "What is the purpose of a PivotTable?",
            "answer": "A PivotTable summarizes and analyses data by grouping fields and calculating values."
        },
        {
            "question": "What is the difference between COUNT and COUNTA?",
            "answer": "COUNT counts numeric cells, while COUNTA counts non-empty cells."
        },
        {
            "question": "What is VLOOKUP used for?",
            "answer": "VLOOKUP searches for a value in the first column of a range and returns a value from another column in the same row."
        }
    ],
    "Power BI": [
        {
            "question": "What is DAX in Power BI?",
            "answer": "DAX is a formula language used to create calculations such as measures and calculated columns."
        },
        {
            "question": "What is the difference between a measure and a calculated column?",
            "answer": "A calculated column is computed row by row and stored in the model. A measure is calculated at query time based on filter context."
        },
        {
            "question": "What is a slicer?",
            "answer": "A slicer is a visual filter that lets report users interactively filter data."
        }
    ],
    "HR": [
        {
            "question": "Tell me about yourself.",
            "answer": "Give a brief introduction covering your education, relevant skills, projects, and the role you are targeting."
        },
        {
            "question": "Why do you want to become a Data Analyst?",
            "answer": "Explain your interest in working with data, finding insights, and supporting decisions, with an example from your learning or project work."
        },
        {
            "question": "What is one of your strengths?",
            "answer": "Choose a genuine strength and support it with a short example from your studies or project work."
        }
    ]
}

st.markdown("### Choose Your Interview Topic")

topic = st.selectbox(
    "Select a topic",
    list(question_bank.keys())
)

if "interview_question" not in st.session_state:
    st.session_state.interview_question = None

if st.button("Get a Question", type="primary"):
    st.session_state.interview_question = random.choice(question_bank[topic])

if st.session_state.interview_question:
    current_question = st.session_state.interview_question

    st.markdown("### Practice Question")

    st.markdown(
        f"""
        <div class="question-card">
            <div class="question-label">Your Question</div>
            <p class="question-text">{current_question['question']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    user_answer = st.text_area(
        "Write your answer here",
        key=f"answer_{topic}_{current_question['question']}",
        height=180,
        placeholder="Type your answer in your own words..."
    )

    with st.expander("Show sample answer"):
        st.write(current_question["answer"])

    if user_answer.strip():
        st.caption("Tip: Answer in your own words, then compare it with the sample answer.")
else:
    st.info("Select a topic and click **Get a Question** to begin.")