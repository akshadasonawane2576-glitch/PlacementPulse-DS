import sys
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = BASE_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from ai_coach import get_ai_coaching_response

st.set_page_config(
    page_title="AI Placement Coach | PlacementPulse DS",
    page_icon="🤖",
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

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #E7DDED !important;
    border-radius: 16px !important;
    padding: 16px !important;
    margin-bottom: 12px !important;
}

div[data-testid="stChatMessage"] *,
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p {
    color: #2D183D !important;
    opacity: 1 !important;
}

/* Chat input box */
div[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #B99ACD !important;
    border-radius: 14px !important;
}

div[data-testid="stChatInput"] textarea,
div[data-testid="stChatInput"] textarea:focus {
    color: #2D183D !important;
    -webkit-text-fill-color: #2D183D !important;
    caret-color: #2D183D !important;
    background: #FFFFFF !important;
    opacity: 1 !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #6B5A75 !important;
    -webkit-text-fill-color: #6B5A75 !important;
    opacity: 1 !important;
}

/* Buttons */
div.stButton > button {
    background: #654080;
    color: #FFFFFF;
    border: 1px solid #654080;
    border-radius: 10px;
    font-weight: 700;
}

div.stButton > button:hover {
    background: #3D245B;
    color: #FFFFFF;
    border-color: #3D245B;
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
    <div class="pp-kicker">YOUR PERSONAL PLACEMENT GUIDE</div>
    <h1>🤖 AI Placement Coach</h1>
    <p>Ask for help with placement preparation, resumes, interviews, or Data Analyst and Data Science skills.</p>
</div>
""", unsafe_allow_html=True)

# ---------- CHAT HISTORY ----------
if "coach_messages" not in st.session_state:
    st.session_state["coach_messages"] = []

for message in st.session_state["coach_messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------- USER PROMPT ----------
prompt = st.chat_input("Ask your placement coach...")

if prompt:
    st.session_state["coach_messages"].append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Your coach is thinking..."):
            response = get_ai_coaching_response(prompt)
        st.markdown(response)

    st.session_state["coach_messages"].append({
        "role": "assistant",
        "content": response
    })

# ---------- CLEAR CHAT ----------
if st.session_state["coach_messages"]:
    if st.button("Clear Chat"):
        st.session_state["coach_messages"] = []
        st.rerun()