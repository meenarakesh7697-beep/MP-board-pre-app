import streamlit as st

st.set_page_config(page_title="MP Board Class 8 Quick Prep", page_icon="📘")
st.title("📘 MP Board Class 8 & Gyanoday Quick Prep")

# Weak topics track karne ke liye session_state
if "weak_topics" not in st.session_state:
    st.session_state.weak_topics = []

questions = [
    {
        "subject": "SST",
        "topic": "History - 1857 Revolt",
        "q": "1857 की क्रांति कहाँ से शुरू हुई थी?",
        "options": ["मेरठ", "भोपाल", "इंदौर", "झांसी"],
        "ans": "मेरठ",
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Sangya",
        "q": "'हिमालय' किस प्रकार की संज्ञा है?",
        "options": ["जातिवाचक", "व्यक्तिवाचक", "भाववाचक", "समूहवाचक"],
        "ans": "व्यक्तिवाचक",
    },
]

score = 0
for i, item in enumerate(questions):
    st.subheader(f"{item['subject']} | {item['topic']}")
    choice = st.radio(item["q"], item["options"], key=f"q_{i}")
    if choice == item["ans"]:
        score += 1
    elif choice not in st.session_state.weak_topics and st.button(f"Mark '{item['topic']}' weak", key=f"w_{i}"):
        st.session_state.weak_topics.append(item["topic"])

st.divider()
st.write(f"**आपका स्कोर:** {score} / {len(questions)}")

if st.session_state.weak_topics:
    st.warning("कमज़ोर टॉपिक (Revision ज़रूरी): " + ", ".join(set(st.session_state.weak_topics)))
import streamlit as st

st.set_page_config(page_title="MP Board Class 8 Quick Prep", page_icon="📘")
st.title("📘 MP Board Class 8 & Gyanoday Quick Prep")

# Weak topics track karne ke liye session_state
if "weak_topics" not in st.session_state:
    st.session_state.weak_topics = []

questions = [
    {
        "subject": "SST",
        "topic": "History - 1857 Revolt",
        "q": "1857 की क्रांति कहाँ से शुरू हुई थी?",
        "options": ["मेरठ", "भोपाल", "इंदौर", "झांसी"],
        "ans": "मेरठ",
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Sangya",
        "q": "'हिमालय' किस प्रकार की संज्ञा है?",
        "options": ["जातिवाचक", "व्यक्तिवाचक", "भाववाचक", "समूहवाचक"],
        "ans": "व्यक्तिवाचक",
    },
]

score = 0
for i, item in enumerate(questions):
    st.subheader(f"{item['subject']} | {item['topic']}")
    choice = st.radio(item["q"], item["options"], key=f"q_{i}")
    if choice == item["ans"]:
        score += 1
    elif choice not in st.session_state.weak_topics and st.button(f"Mark '{item['topic']}' weak", key=f"w_{i}"):
        st.session_state.weak_topics.append(item["topic"])

st.divider()
st.write(f"**आपका स्कोर:** {score} / {len(questions)}")

if st.session_state.weak_topics:
    st.warning("कमज़ोर टॉपिक (Revision ज़रूरी): " + ", ".join(set(st.session_state.weak_topics)))
