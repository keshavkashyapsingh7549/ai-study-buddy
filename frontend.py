import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Study Buddy", layout="wide")

st.title("🤖 AI Study Buddy")

# Sidebar
feature = st.sidebar.selectbox(
    "Choose Feature",
    ["Chat", "Explain Topic", "Generate Quiz", "Upload PDF Summary", "Document Q&A"]
)

# ---------------- CHAT (ChatGPT Style) ----------------
if feature == "Chat":

    st.header("💬 Chat with AI")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if prompt := st.chat_input("Ask something..."):

        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        response = requests.post(
            f"{BACKEND_URL}/chat",
            json={
                "conversation_id": "student1",
                "message": prompt
            }
        )

        ai_reply = response.json()["reply"]

        st.session_state.messages.append(
            {"role": "assistant", "content": ai_reply}
        )

        with st.chat_message("assistant"):
            st.markdown(ai_reply)

# ---------------- EXPLAIN ----------------
elif feature == "Explain Topic":

    st.header("📖 Explain Topic")

    topic = st.text_input("Enter Topic")

    if st.button("Explain"):
        response = requests.post(
            f"{BACKEND_URL}/explain",
            json={"topic": topic}
        )
        st.write(response.json()["explanation"])

# ---------------- QUIZ ----------------
elif feature == "Generate Quiz":

    st.header("📝 Generate Quiz")

    topic = st.text_input("Enter Topic")

    if st.button("Generate"):
        response = requests.post(
            f"{BACKEND_URL}/quiz",
            json={"topic": topic}
        )
        st.write(response.json()["quiz"])

# ---------------- PDF SUMMARY ----------------
elif feature == "Upload PDF Summary":

    st.header("📄 Upload PDF & Get Summary")

    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded_file and st.button("Summarize"):
        files = {"file": uploaded_file}
        response = requests.post(
            f"{BACKEND_URL}/upload-pdf-summary",
            files=files
        )
        st.write(response.json()["summary"])

# ---------------- DOCUMENT Q&A ----------------
elif feature == "Document Q&A":

    st.header("📚 Ask Questions From Uploaded PDF")

    uploaded_file = st.file_uploader("Upload PDF for RAG", type=["pdf"])

    if uploaded_file and st.button("Process Document"):
        files = {"file": uploaded_file}
        requests.post(f"{BACKEND_URL}/upload-pdf-rag", files=files)
        st.success("Document processed!")

    question = st.text_input("Ask a Question")

    if st.button("Ask"):
        response = requests.post(
            f"{BACKEND_URL}/ask-document",
            json={"question": question}
        )
        st.write(response.json()["answer"])