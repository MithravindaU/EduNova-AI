import random
import re
from difflib import get_close_matches

import streamlit as st


st.set_page_config(
    page_title="EduNova AI",
    page_icon="🎓",
    layout="centered",
)

# EduNova is a small rule-based learning assistant, not an LLM.
INTENTS = {
    "greeting": {
        "phrases": ["hi", "hello", "hey", "good morning", "good evening"],
        "replies": ["Hello! What are you learning today? 👋", "Hey! Ask me a student or technology question."],
    },
    "machine learning": {
        "phrases": ["machine learning", "what is ml", "ml", "what is machine learning"],
        "replies": [
            "Machine Learning is a branch of AI where systems learn patterns from data.",
            "ML uses examples and data to make predictions or decisions without writing every rule by hand.",
        ],
    },
    "artificial intelligence": {
        "phrases": ["artificial intelligence", "what is ai", "ai", "define ai"],
        "replies": [
            "Artificial Intelligence is the field of building systems that perform tasks associated with intelligent behavior.",
            "AI includes areas such as machine learning, language processing, planning, and perception.",
        ],
    },
    "robotics": {
        "phrases": ["robotics", "robot", "what is robotics"],
        "replies": [
            "Robotics combines mechanical systems, electronics, sensors, and control software to build machines that act in the physical world.",
            "A robot commonly uses sensors to observe, a controller to decide, and actuators to move.",
        ],
    },
    "python": {
        "phrases": ["python", "what is python", "python programming"],
        "replies": [
            "Python is a high-level programming language known for readable syntax and a large ecosystem.",
            "Python is widely used in automation, data analysis, AI, and web development.",
        ],
    },
    "study tips": {
        "phrases": ["study tips", "how to study", "exam preparation", "study plan"],
        "replies": [
            "Try active recall: close your notes, explain the idea from memory, then check what you missed.",
            "Break a topic into small chunks, practise questions, and revisit difficult ideas after a short gap.",
        ],
    },
    "goodbye": {
        "phrases": ["bye", "goodbye", "see you"],
        "replies": ["Goodbye! Keep exploring. 👋", "See you next time. Happy learning!"],
    },
}


def normalize(text: str) -> str:
    """Lowercase text and remove punctuation for matching."""
    return re.sub(r"[^a-z0-9 ]+", " ", text.lower()).strip()


def get_response(message: str) -> str:
    """Return a reply using name memory and simple fuzzy intent matching."""
    cleaned = normalize(message)

    name_match = re.fullmatch(r"my name is ([a-z][a-z '\-]{0,39})", cleaned)
    if name_match:
        name = name_match.group(1).strip().title()
        st.session_state.memory["name"] = name
        return f"Nice to meet you, {name}! I'll remember your name during this chat."

    if cleaned in {"what is my name", "whats my name", "do you know my name"}:
        name = st.session_state.memory.get("name")
        return f"Your name is {name}." if name else "You haven't told me your name in this chat yet."

    phrases = {
        phrase: category
        for category, details in INTENTS.items()
        for phrase in details["phrases"]
    }

    # Prefer exact or contained phrases before fuzzy matching.
    for phrase, category in phrases.items():
        if cleaned == phrase or (len(phrase) > 3 and phrase in cleaned):
            return random.choice(INTENTS[category]["replies"])

    matches = get_close_matches(cleaned, list(phrases), n=1, cutoff=0.76)
    if matches:
        category = phrases[matches[0]]
        return random.choice(INTENTS[category]["replies"])

    return (
        "I don't have a prepared answer for that yet. I can currently help with "
        "AI, machine learning, robotics, Python, and study tips."
    )


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "memory" not in st.session_state:
    st.session_state.memory = {}

st.title("🎓 EduNova AI")
st.caption("A small student assistant built with Python and Streamlit")
st.info(
    "EduNova uses predefined responses and fuzzy phrase matching. "
    "It is an educational chatbot prototype, not a generative AI model."
)

with st.sidebar:
    st.subheader("About EduNova")
    st.write("Explore beginner-friendly topics in AI, programming, robotics, and study skills.")
    st.write("Name memory lasts only for the current Streamlit session.")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.memory = {}
        st.rerun()

for sender, message in st.session_state.chat_history:
    with st.chat_message(sender):
        st.markdown(message)

user_message = st.chat_input("Ask EduNova something...")
if user_message:
    reply = get_response(user_message)
    st.session_state.chat_history.append(("user", user_message))
    st.session_state.chat_history.append(("assistant", reply))
    st.rerun()
