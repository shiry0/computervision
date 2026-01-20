import streamlit as st
import random

st.set_page_config(page_title="MCQ Quiz App", page_icon="✅", layout="centered")

# -----------------------------
# Question Banks
# -----------------------------
FOR_LOOP_QUIZ = [
    {
        "q": "What is the main purpose of a for loop?",
        "options": [
            "To repeat code multiple times",
            "To delete variables",
            "To open a file",
            "To draw pictures"
        ],
        "answer": "To repeat code multiple times",
        "explain": "A for loop helps you repeat a task (like printing) without writing the same line again and again."
    },
    {
        "q": "What does range(5) produce in a for loop?",
        "options": [
            "1, 2, 3, 4, 5",
            "0, 1, 2, 3, 4",
            "5, 4, 3, 2, 1",
            "Only 5"
        ],
        "answer": "0, 1, 2, 3, 4",
        "explain": "range(5) starts at 0 and stops before 5."
    },
    {
        "q": "Which code prints Hello 3 times?",
        "options": [
            "for i in range(3): print('Hello')",
            "for i in range(1,3): print('Hello')",
            "for i in range(3,1): print('Hello')",
            "print('Hello' * 3)"
        ],
        "answer": "for i in range(3): print('Hello')",
        "explain": "range(3) runs the loop 3 times: 0, 1, 2."
    },
    {
        "q": "What is the loop variable in: for cat in animals: ?",
        "options": ["for", "animals", "cat", ":"],
        "answer": "cat",
        "explain": "The loop variable is the name that changes each time the loop runs (here it is 'cat')."
    },
    {
        "q": "Why are loops useful when you have a list?",
        "options": [
            "They can go through each item one by one",
            "They make the computer slower",
            "They delete the list",
            "They stop the program"
        ],
        "answer": "They can go through each item one by one",
        "explain": "Loops are perfect for doing something with every item in a list."
    },
]

CV_KIDS_QUIZ = [
    {
        "q": "What does Computer Vision mean?",
        "options": [
            "Teaching computers to see and understand pictures and videos",
            "Teaching computers to cook food",
            "Teaching computers to play music only",
            "Teaching computers to type faster"
        ],
        "answer": "Teaching computers to see and understand pictures and videos",
        "explain": "Computer Vision is about computers understanding images and videos."
    },
    {
        "q": "Which is an example of Computer Vision mentioned in the slides?",
        "options": [
            "Face unlock on phone",
            "Making coffee",
            "Writing poetry only",
            "Charging a battery"
        ],
        "answer": "Face unlock on phone",
        "explain": "Face unlock uses the camera to recognize your face."
    },
    {
        "q": "Binary Classification means choosing between how many options?",
        "options": ["One", "Two", "Three", "Ten"],
        "answer": "Two",
        "explain": "Binary classification is always two choices."
    },
    {
        "q": "Which pair is a Binary Classification example?",
        "options": [
            "Cat / Dog / Bird",
            "Red / Blue / Green",
            "Yes / No",
            "Apple / Orange / Mango"
        ],
        "answer": "Yes / No",
        "explain": "Binary means two options like Yes/No, True/False."
    },
    {
        "q": "In 'Actions using Computer Vision', what idea is explained?",
        "options": [
            "Computer looks at an image and then does something based on what it sees",
            "Computer only stores pictures and never reacts",
            "Computer can only read books",
            "Computer only plays games"
        ],
        "answer": "Computer looks at an image and then does something based on what it sees",
        "explain": "It’s not only recognizing—it can take an action after recognizing."
    },
]
# These CV questions are based on your PDF content. :contentReference[oaicite:1]{index=1}


QUIZ_SETS = {
    "For Loop Basics (Python)": FOR_LOOP_QUIZ,
    "Computer Vision for Kids": CV_KIDS_QUIZ
}

# -----------------------------
# Helper functions
# -----------------------------
def reset_quiz():
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.answers = {}
    st.session_state.finished = False


def load_quiz(quiz_name):
    # shuffle for fun, but keep it stable per session
    questions = QUIZ_SETS[quiz_name].copy()
    random.shuffle(questions)
    st.session_state.questions = questions


# -----------------------------
# UI
# -----------------------------
st.title("✅ MCQ Quiz App")
st.write("Pick a quiz, answer questions, and see your score at the end!")

quiz_name = st.selectbox("Choose a quiz:", list(QUIZ_SETS.keys()))

if "quiz_name" not in st.session_state or st.session_state.quiz_name != quiz_name:
    st.session_state.quiz_name = quiz_name
    load_quiz(quiz_name)
    reset_quiz()

# init state
if "questions" not in st.session_state:
    load_quiz(quiz_name)
if "index" not in st.session_state:
    reset_quiz()

questions = st.session_state.questions
i = st.session_state.index

# Progress
st.progress(i / len(questions))

# If finished
if st.session_state.finished:
    st.subheader("🎉 Quiz Finished!")
    st.write(f"✅ Your Score: **{st.session_state.score} / {len(questions)}**")

    with st.expander("Review answers"):
        for idx, q in enumerate(questions):
            user_ans = st.session_state.answers.get(idx, "Not answered")
            correct = q["answer"]
            st.markdown(f"**Q{idx+1}. {q['q']}**")
            st.write(f"Your answer: {user_ans}")
            st.write(f"Correct answer: {correct}")
            st.write(f"Why: {q['explain']}")
            st.divider()

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔁 Restart Quiz"):
            load_quiz(quiz_name)
            reset_quiz()
            st.rerun()
    with col2:
        st.info("Tip: Try the other quiz set from the dropdown!")
    st.stop()

# Current question
q = questions[i]
st.subheader(f"Question {i+1} / {len(questions)}")
st.write(q["q"])

# Remember user's previous selection if they go back
default = st.session_state.answers.get(i, None)
choice = st.radio("Choose one:", q["options"], index=q["options"].index(default) if default in q["options"] else 0)

# Buttons
c1, c2, c3 = st.columns([1, 1, 1])

with c1:
    if st.button("⬅️ Back", disabled=(i == 0)):
        st.session_state.index -= 1
        st.rerun()

with c2:
    if st.button("✅ Submit Answer"):
        st.session_state.answers[i] = choice
        # score only once per question (don’t double count)
        # Recalculate score simply:
        score = 0
        for idx, qq in enumerate(questions):
            if st.session_state.answers.get(idx) == qq["answer"]:
                score += 1
        st.session_state.score = score

        if choice == q["answer"]:
            st.success("Correct! ✅")
        else:
            st.error("Oops! Not correct ❌")
        st.caption("Explanation: " + q["explain"])

with c3:
    if st.button("➡️ Next"):
        st.session_state.answers[i] = choice

        # update score safely
        score = 0
        for idx, qq in enumerate(questions):
            if st.session_state.answers.get(idx) == qq["answer"]:
                score += 1
        st.session_state.score = score

        if i < len(questions) - 1:
            st.session_state.index += 1
            st.rerun()
        else:
            st.session_state.finished = True
            st.rerun()

st.caption(f"Score so far: {st.session_state.score}")
