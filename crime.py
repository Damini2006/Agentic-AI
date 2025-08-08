# pip install streamlit
import streamlit as st
import random
from datetime import datetime

# Set page aesthetic
st.set_page_config(page_title="Shadow Clues", layout="wide")
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1601987077420-4a59f3d11ac0");
        background-size: cover;
        background-attachment: fixed;
        color: white;
    }
    .title-text {
        font-size: 40px;
        font-weight: bold;
        text-shadow: 1px 1px 2px #000000;
    }
    .section-header {
        font-size: 28px;
        margin-top: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown("<div class='title-text'>🕵️‍♀️ Shadow Clues: The AI Detective Chronicles</div>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🧩 Game Options")
    case_selected = st.selectbox("Choose a Case", ["The Silent Gallery", "Murder at Maple Street", "The Missing Heirloom"])
    enable_ai_analysis = st.checkbox("Enable AI Inconsistency Analysis")
    show_dashboard = st.checkbox("Show Intelligence Dashboard")

# Dummy data for agents
suspects = ["Alex Carter", "Jamie Lin", "Morgan Rivera"]
witnesses = ["Emma Hall", "Noah Bennett"]
clues = ["Blood-stained glove", "Shattered vase", "Hidden diary"]

# Main game view
st.markdown("<div class='section-header'>🎯 Case Brief</div>", unsafe_allow_html=True)
st.write(f"Case: **{case_selected}**")
st.write("A mysterious crime has occurred. You're the lead detective. Collect clues, talk to witnesses and suspects, and solve the mystery!")

# Clue area
st.markdown("<div class='section-header'>🔎 Clues Found</div>", unsafe_allow_html=True)
st.write(", ".join(random.sample(clues, k=2)))

# Agent interaction
st.markdown("<div class='section-header'>🧠 Agent Interactions</div>", unsafe_allow_html=True)
selected_agent = st.selectbox("Talk to an Agent", suspects + witnesses)
question = st.text_input("Ask a question:")
if question:
    st.success(f"{selected_agent} responds: 'I don't recall seeing anything... or do I?'")
    if enable_ai_analysis:
        st.warning("AI Insight: Possible inconsistency detected with previous testimony.")

# Intelligence Dashboard
if show_dashboard:
    st.markdown("<div class='section-header'>📊 Intelligence Dashboard</div>", unsafe_allow_html=True)
    st.bar_chart({"Alibi Confidence": [0.7, 0.5, 0.9]})
    st.line_chart({"Clue Discovery Timeline": [1, 2, 3, 5, 8, 13]})

# Solve case
st.markdown("<div class='section-header'>⚖️ Final Deduction</div>", unsafe_allow_html=True)
final_guess = st.selectbox("Who do you think committed the crime?", suspects)
if st.button("🔒 Lock in Guess"):
    st.balloons()
    st.success(f"Your final guess: {final_guess}. Case report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.")
