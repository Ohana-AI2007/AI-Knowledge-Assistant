import streamlit as st
import os
from dotenv import load_dotenv

from database.db import create_database
from database.models import (
    create_chat,
    save_message,
    get_messages,
    get_chats,
    save_document,
    get_documents
)

from vectorstore.chroma_store import load_vectorstore
from document_loader.pdf_loader import extract_pdf_text
from document_loader.text_splitter import split_text
from vectorstore.chroma_store import create_vectorstore
from llm.openai_chat import load_llm


# ==================================
# INITIAL SETUP
# ==================================

load_dotenv()

create_database()

UPLOAD_FOLDER = "upload"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==================================
# MAIN APP
# ==================================

def main():

    st.set_page_config(
        page_title="AI Knowledge Assistant",
        page_icon="🤖",
        layout="wide"
    )

    # Session State
    if "chat_id" not in st.session_state:
        st.session_state.chat_id = None

    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = False

    if "vectorstore" not in st.session_state:
        try:
            st.session_state.vectorstore = load_vectorstore()
        except:
            st.session_state.vectorstore = None

    # Sidebar
    with st.sidebar:

        st.title("💬 Chat History")

        if st.button("➕ New Chat"):

            st.session_state.chat_id = create_chat(
                user_id=1,
                title="New Chat"
            )

            st.session_state.vectorstore = None
            st.session_state.pdf_processed = False

            st.rerun()

        st.divider()

        chats = get_chats()

        for chat_id, title in chats:

            if st.button(
                f"📄 {title}",
                key=f"chat_{chat_id}"
            ):
                st.session_state.chat_id = chat_id

                try:
                    st.session_state.vectorstore = load_vectorstore()
                except:
                    st.session_state.vectorstore = None

                st.rerun()

    # Main Page
    st.title("🤖 AI Knowledge Assistant")

    # Show Documents
    if st.session_state.chat_id:

        docs = get_documents(
            st.session_state.chat_id
        )

        if docs:

            st.subheader("📂 Uploaded Documents")

            for file_name, _ in docs:
                st.write(f"📄 {file_name}")

    # Show Old Chat
    if st.session_state.chat_id:

        messages = get_messages(
            st.session_state.chat_id
        )

        for role, content in messages:

            with st.chat_message(role):
                st.write(content)

    # ==================================
    # PDF UPLOAD
    # ==================================

    pdf_files = st.file_uploader(
        "Upload PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if pdf_files and not st.session_state.pdf_processed:
    
        with st.spinner("Processing PDFs..."):

            if st.session_state.chat_id is None:

                st.session_state.chat_id = create_chat(
                    user_id=1,
                    title="PDF Chat"
                )

            all_text = ""

            for pdf_file in pdf_files:

                file_path = os.path.join(
                    UPLOAD_FOLDER,
                    pdf_file.name
                )

                with open(file_path, "wb") as f:
                    f.write(
                        pdf_file.getbuffer()
                    )

                save_document(
                    st.session_state.chat_id,
                    pdf_file.name,
                    file_path
                )

                text = extract_pdf_text(
                    pdf_file
                )

                if text:
                    all_text += text + "\n"

            chunks = split_text(
                all_text
            )

            vectorstore = create_vectorstore(
                chunks
            )

            st.session_state.vectorstore = vectorstore
            st.session_state.pdf_processed = True

            st.success(
                f"{len(pdf_files)} PDF(s) Processed Successfully"
            )

            st.write(
                f"Total Chunks: {len(chunks)}"
            )

    # ==================================
    # CHAT INPUT
    # ==================================

    question = st.chat_input(
        "Ask a question..."
    )

    if question:

        if st.session_state.chat_id is None:

            st.session_state.chat_id = create_chat(
                user_id=1,
                title=question[:30]
            )

        save_message(
            st.session_state.chat_id,
            "user",
            question
        )

        with st.chat_message("user"):
            st.write(question)

        if st.session_state.vectorstore is None:

            answer = "Please upload a PDF first."

        else:

            docs = (
                st.session_state.vectorstore
                .similarity_search(
                    question,
                    k=3
                )
            )

            context = "\n\n".join(
                [
                    doc.page_content
                    for doc in docs
                ]
            )

            llm = load_llm()

            prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

            response = llm.invoke(
                prompt
            )

            answer = response.content

        save_message(
            st.session_state.chat_id,
            "assistant",
            answer
        )

        with st.chat_message("assistant"):
            st.write(answer)

        st.rerun()


if __name__ == "__main__":
    main()






 