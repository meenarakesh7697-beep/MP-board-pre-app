import streamlit as st

st.set_page_config(page_title="MP Board Class 8 & Gyanoday Quick Prep", page_icon="📚")

st.title("📚 MP Board Class 8 & Gyanoday Quick Prep")

if "weak_topics" not in st.session_state:
    st.session_state.weak_topics = []

questions = [
    {
        "subject": "SST",
        "topic": "History - 1857 Revolt",
        "q": "Where did the Revolt of 1857 start?",
        "options": ["Meerut", "Bhopal", "Indore", "Jhansi"],
        "ans": "Meerut"
    },
    {
        "subject": "SST",
        "topic": "History - Tribal Societies",
        "q": "Who was known as 'Dharti Aba' among the Mundas?",
        "options": ["Birsa Munda", "Sidhu", "Kanhu", "Tantiya Bhil"],
        "ans": "Birsa Munda"
    },
    {
        "subject": "SST",
        "topic": "History - British Rule",
        "q": "In which year did the Battle of Plassey take place?",
        "options": ["1757", "1764", "1857", "1885"],
        "ans": "1757"
    },
    {
        "subject": "SST",
        "topic": "Civics - Constitution",
        "q": "Who is known as the Father of the Indian Constitution?",
        "options": ["Dr. B.R. Ambedkar", "Mahatma Gandhi", "Jawaharlal Nehru", "Sardar Patel"],
        "ans": "Dr. B.R. Ambedkar"
    },
    {
        "subject": "SST",
        "topic": "Geography - Resources",
        "q": "Which of the following is a non-renewable resource?",
        "options": ["Coal", "Solar Energy", "Wind Energy", "Water"],
        "ans": "Coal"
    },
    {
        "subject": "SST",
        "topic": "Geography - Agriculture",
        "q": "Which type of farming is practiced to meet family needs?",
        "options": ["Subsistence Farming", "Commercial Farming", "Plantation", "Extensive Farming"],
        "ans": "Subsistence Farming"
    },
    {
        "subject": "SST",
        "topic": "Civics - Judiciary",
        "q": "At the apex of the Indian judicial system is the:",
        "options": ["Supreme Court", "High Court", "District Court", "Lok Adalat"],
        "ans": "Supreme Court"
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Sangya",
        "q": "'हिमालय' किस प्रकार की संज्ञा है?",
        "options": ["व्यक्तिवाचक", "जातिवाचक", "भाववाचक", "समूहवाचक"],
        "ans": "व्यक्तिवाचक"
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Ling",
        "q": "'कवि' शब्द का स्त्रीलिंग रूप क्या होगा?",
        "options": ["कवयित्री", "कवित्री", "कवयत्री", "काव्य"],
        "ans": "कवयित्री"
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Vachan",
        "q": "'चिड़िया' शब्द का बहुवचन क्या होगा?",
        "options": ["चिड़ियाँ", "चिड़ियाँ", "चिडियाएं", "चिड़ियाँ"],
        "ans": "चिड़ियाँ"
    },
    {
        "subject": "Hindi",
        "topic": "Grammar - Samas",
        "q": "'यथाशक्ति' में कौन सा समास है?",
        "options": ["अव्ययीभाव", "तत्पुरुष", "द्वंद्व", "बहुव्रीहि"],
        "ans": "अव्ययीभाव"
    },
    {
        "subject": "English",
        "topic": "Grammar - Tenses",
        "q": "Identify the tense: 'She is reading a book.'",
        "options": ["Present Continuous", "Simple Present", "Past Continuous", "Present Perfect"],
        "ans": "Present Continuous"
    },
    {
        "subject": "English",
        "topic": "Grammar - Articles",
        "q": "Fill in the blank: 'He is ____ honest man.'",
        "options": ["an", "a", "the", "no article"],
        "ans": "an"
    },
    {
        "subject": "English",
        "topic": "Grammar - Prepositions",
        "q": "The cat jumped ____ the table.",
        "options": ["onto", "in", "at", "between"],
        "ans": "onto"
    }
]

score = 0
for i, item in enumerate(questions):
    st.subheader(f"{i+1}. {item['subject']} | {item['topic']}")
    choice = st.radio(item["q"], item["options"], key=f"q_{i}", index=None)
    if choice == item["ans"]:
        score += 1
    elif choice is not None:
        if "weak_topics" not in st.session_state:
            st.session_state.weak_topics = []
        if item["topic"] not in st.session_state.weak_topics:
            st.session_state.weak_topics.append(item["topic"])

st.divider()
st.write(f"### आपका स्कोर: {score} / {len(questions)}")

if st.session_state.weak_topics:
    st.warning("⚠️ कमज़ोर टॉपिक्स (Revision ज़रूरी): " + ", ".join(set(st.session_state.weak_topics)))

if st.button("🔄 स्कोर रीसेट करें", type="secondary"):
    st.session_state.weak_topics = []
    st.rerun()
st.rerun()
