import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="AI Student Support Chatbot",
    page_icon="🎓",
    layout="wide"
)

# ---------------- Sidebar ----------------
with st.sidebar:
    st.image("https://img.icons8.com/color/96/graduation-cap.png", width=80)
    st.title("AI Student Bot")

    st.markdown("---")

    st.subheader("📚 Services")

    st.write("🎓 Admission")
    st.write("💰 Fee Structure")
    st.write("📖 Library")
    st.write("🏠 Hostel")
    st.write("📝 Examination")
    st.write("💼 Placement")
    st.write("🎁 Scholarship")
    st.write("🚌 Transport")
    st.write("📞 Contact")

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------- Header ----------------

st.title("🎓 AI Student Support Chatbot")

st.markdown("""
Welcome to the **AI Student Support Chatbot**.

Ask me anything about:

- 🎓 Admissions
- 💰 Fees
- 📖 Library
- 📝 Exams
- 🏠 Hostel
- 💼 Placements
- 🎁 Scholarships
- 🚌 Transport
""")

# ---------------- Chat ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])
        st.subheader("💡 Frequently Asked Questions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🎓 Admission"):
        st.session_state.messages.append(
            {"role": "user", "content": "Admission"}
        )

with col2:
    if st.button("💰 Fees"):
        st.session_state.messages.append(
            {"role": "user", "content": "Fees"}
        )

with col3:
    if st.button("📚 Library"):
        st.session_state.messages.append(
            {"role": "user", "content": "Library"}
        )

user_input = st.chat_input("Type your question here...")

if user_input:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )

    with st.chat_message("user"):
        st.write(user_input)

    response = get_response(user_input)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )

    with st.chat_message("assistant"):
        st.write(response)

# ---------------- Footer ----------------

st.markdown("---")

st.caption("Developed by Harshit Verma | B.Tech CSE Mini Project | Version 2.0")