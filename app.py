import os
import streamlit as st

from pdf_processor import extract_text
from rag import create_db, ask_question


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Mini RAG",
    page_icon="📚"
)


# ==========================================
# INITIALIZE CHAT HISTORY
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []


# ==========================================
# TITLE
# ==========================================

st.title("📚 AI PDF Knowledge Assistant")

st.write(
    "Upload multiple PDFs and ask questions about their content."
)


# ==========================================
# MULTIPLE PDF UPLOAD
# ==========================================

uploaded_files = st.file_uploader(
    "Upload your PDFs",
    type=["pdf"],
    accept_multiple_files=True
)


# ==========================================
# PROCESS PDFs
# ==========================================

if uploaded_files:

    st.write(
        f"📄 {len(uploaded_files)} PDF(s) selected."
    )

    # Display uploaded file names
    for file in uploaded_files:
        st.write(f"• {file.name}")

    # Process button
    if st.button("Process PDFs"):

        all_text = ""

        with st.spinner("Processing PDFs..."):

            # Create uploads folder
            os.makedirs("uploads", exist_ok=True)

            # Process every PDF
            for uploaded_file in uploaded_files:

                file_path = os.path.join(
                    "uploads",
                    uploaded_file.name
                )

                # Save PDF
                with open(file_path, "wb") as f:
                    f.write(
                        uploaded_file.getbuffer()
                    )

                # Extract text
                text = extract_text(file_path)

                if text and text.strip():

                    all_text += (
                        "\n\n"
                        "====================================\n"
                        f"FILE: {uploaded_file.name}\n"
                        "====================================\n\n"
                    )

                    all_text += text

                else:

                    st.warning(
                        f"⚠️ Could not extract text from "
                        f"{uploaded_file.name}"
                    )

        # ======================================
        # CREATE DATABASE
        # ======================================

        if all_text.strip():

            with st.spinner(
                "Creating knowledge database..."
            ):

                db = create_db(all_text)

                st.session_state["db"] = db

            # Clear old chat when new PDFs are processed
            st.session_state["chat_history"] = []

            st.success(
                f"✅ {len(uploaded_files)} PDF(s) "
                "processed successfully!"
            )

        else:

            st.error(
                "❌ Could not extract text from "
                "any uploaded PDF."
            )


# ==========================================
# CHAT SECTION
# ==========================================

if "db" in st.session_state:

    st.divider()

    st.subheader("💬 Chat with your PDFs")


    # ======================================
    # DISPLAY CHAT HISTORY
    # ======================================

    for i, chat in enumerate(
        st.session_state["chat_history"]
    ):

        # -------------------------------
        # USER QUESTION
        # -------------------------------

        with st.chat_message("user"):

            st.write(
                chat["question"]
            )


        # -------------------------------
        # AI ANSWER
        # -------------------------------

        with st.chat_message("assistant"):

            st.write(
                chat["answer"]
            )


            # ---------------------------
            # DOWNLOAD ANSWER
            # ---------------------------

            answer_text = chat["answer"]

            # Make sure download data is text
            if isinstance(answer_text, list):

                answer_text = "\n".join(
                    str(item)
                    for item in answer_text
                )

            elif isinstance(answer_text, dict):

                answer_text = str(
                    answer_text
                )

            else:

                answer_text = str(
                    answer_text
                )


            st.download_button(
                label="📥 Download Answer",
                data=answer_text,
                file_name=f"answer_{i + 1}.txt",
                mime="text/plain",
                key=f"download_answer_{i}"
            )


    # ======================================
    # QUESTION INPUT
    # ======================================

    question = st.chat_input(
        "Ask a question about your PDFs..."
    )


    # ======================================
    # ASK QUESTION
    # ======================================

    if question:

        # -------------------------------
        # DISPLAY USER QUESTION
        # -------------------------------

        with st.chat_message("user"):

            st.write(question)


        # -------------------------------
        # GENERATE ANSWER
        # -------------------------------

        with st.chat_message("assistant"):

            with st.spinner(
                "Searching documents..."
            ):

                answer = ask_question(
                    st.session_state["db"],
                    question
                )


            # ---------------------------
            # CONVERT ANSWER TO TEXT
            # ---------------------------

            if isinstance(answer, list):

                answer = "\n".join(
                    str(item)
                    for item in answer
                )

            elif isinstance(answer, dict):

                answer = str(answer)

            else:

                answer = str(answer)


            # ---------------------------
            # DISPLAY ANSWER
            # ---------------------------

            st.write(answer)


            # ---------------------------
            # DOWNLOAD NEW ANSWER
            # ---------------------------

            st.download_button(
                label="📥 Download Answer",
                data=answer,
                file_name="answer.txt",
                mime="text/plain",
                key="download_new_answer"
            )


        # ==================================
        # SAVE TO CHAT HISTORY
        # ==================================

        st.session_state["chat_history"].append(
            {
                "question": question,
                "answer": answer
            }
        )


# ==========================================
# CLEAR CHAT
# ==========================================

if st.session_state["chat_history"]:

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state["chat_history"] = []

        st.rerun()