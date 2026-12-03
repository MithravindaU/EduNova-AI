# 🎓 EduNova AI

**A beginner-friendly student assistant chatbot built with Python and Streamlit.**

EduNova is a small rule-based chatbot prototype. It recognizes a limited set of student and technology topics using predefined phrases, fuzzy matching, and temporary session memory.

> **Important:** EduNova is not an LLM or a general-purpose AI assistant. Its replies come from a curated response set. The project demonstrates basic chatbot structure and Streamlit session handling.

## Features

- Streamlit chat interface
- Intent categories for greetings, AI, machine learning, robotics, Python, study tips, and goodbyes
- Exact phrase and fuzzy phrase matching
- Simple name memory during the current session
- Chat history during the current session
- Clear-chat control

## Tech stack

- Python
- Streamlit
- Python `re` and `difflib` standard-library modules

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/MithravindaU/EduNova-AI.git
   cd EduNova-AI
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   streamlit run app.py
   ```

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Main Streamlit application |
| `requirements.txt` | Python dependency |
| `EduNova AI v1.py` | Original development notebook export |
| `EduNova AI v2.py` | Later development notebook export |

The original notebook exports are retained as project history. The recommended entry point is now `app.py`.

## Current limitations

- Responses are predefined. The chatbot does not generate new answers.
- Fuzzy matching can select an unintended category for some phrases.
- Name memory and chat history are temporary and reset when the Streamlit session ends.
- There is no user authentication, database, external language model, or persistent memory.
- The project is an educational prototype, not a production tutoring service.

## Learning goals

This project explores intent matching, basic text normalization, session state, chat history, and building a small interactive Python application.

## Author

**Mithravinda U**

[GitHub profile](https://github.com/MithravindaU)
