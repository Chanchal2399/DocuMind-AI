
import streamlit as st
from rag_pipeline import (
    load_pdf,
    split_into_chunks,
    create_vector_database,
    retrieve_chunks,
    generate_answer
)

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F3F6FB;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

[data-testid="stSidebar"] {
    background: #101B32;
}

[data-testid="stSidebar"] * {
    color: #E8EFF8;
}

.hero {
    background: linear-gradient(120deg, #101B32, #183C59);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
    color: white;
}

.hero p {
    color: #C5D5E8;
    font-size: 15px;
}

.eyebrow {
    color: #51D6C1;
    font-weight: 700;
    letter-spacing: 2px;
    font-size: 12px;
}

.section-title {
    color: #172B48;
    font-size: 21px;
    font-weight: 800;
    margin: 10px 0 15px 0;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #E3EAF2;
    border-radius: 17px;
}

div.stButton > button {
    background: #087F82;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 43px;
}

div.stButton > button:hover {
    background: #06676B;
    color: white;
    border: none;
}

div[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #E5EBF2;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    border-radius: 14px;
}

.metric-card {
    background: white;
    padding: 19px;
    border-radius: 16px;
    border: 1px solid #E4EAF1;
}

.metric-label {
    color: #718096;
    font-size: 13px;
}

.metric-value {
    color: #172B48;
    font-size: 27px;
    font-weight: 800;
}

.upload-note {
    color: #718096;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ---------- SESSION STATE ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None

if "pdf_names" not in st.session_state:
    st.session_state.pdf_names = []


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("## 🧠 DocuMind AI")
    st.caption("DOCUMENT INTELLIGENCE WORKSPACE")

    st.divider()

    st.markdown("### 📁 Your Workspace")

    if st.session_state.pdf_names:
        for name in st.session_state.pdf_names:
            st.markdown(f"📄 {name}")
    else:
        st.caption("No documents processed yet.")

    st.divider()

    if st.session_state.index is not None:
        st.success("Knowledge base ready")
        st.caption(f"{len(st.session_state.chunks)} text chunks indexed")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Powered by FAISS + Groq + Streamlit")


# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="eyebrow">YOUR AI DOCUMENT ASSISTANT</div>
    <h1>Chat with your documents.</h1>
    <p>Upload PDFs, explore information and get intelligent answers
    with source references — all in one place.</p>
</div>
""", unsafe_allow_html=True)


# ---------- METRICS ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">📚 Documents</div>
        <div class="metric-value">{len(st.session_state.pdf_names)}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">🧩 Indexed Chunks</div>
        <div class="metric-value">{len(st.session_state.chunks) if st.session_state.chunks else 0}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    question_count = sum(
        1 for m in st.session_state.messages
        if m["role"] == "user"
    )
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">💬 Questions Asked</div>
        <div class="metric-value">{question_count}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------- UPLOAD SECTION ----------
st.markdown('<div class="section-title">📂 Add your documents</div>',
            unsafe_allow_html=True)

with st.container(border=True):
    uploaded_files = st.file_uploader(
        "Choose one or multiple PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    st.markdown(
        '<div class="upload-note">PDF format only • Multiple documents supported</div>',
        unsafe_allow_html=True
    )

    if st.button("⚡ Process Documents", use_container_width=True):

        if uploaded_files:
            try:
                with st.spinner("Reading and indexing your documents..."):

                    all_documents = []

                    for pdf in uploaded_files:
                        documents = load_pdf(pdf)
                        all_documents.extend(documents)

                    if not all_documents:
                        st.error("No readable text found in these PDFs.")
                        st.stop()

                    chunks = split_into_chunks(all_documents)
                    index = create_vector_database(chunks)

                    st.session_state.chunks = chunks
                    st.session_state.index = index
                    st.session_state.pdf_names = [
                        pdf.name for pdf in uploaded_files
                    ]
                    st.session_state.messages = []

                st.success("Documents processed successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Processing failed: {e}")

        else:
            st.warning("Please upload at least one PDF.")


# ---------- CHAT SECTION ----------
st.markdown('<div class="section-title">💬 Ask your documents</div>',
            unsafe_allow_html=True)

if st.session_state.index is None:

    with st.container(border=True):
        st.markdown("### ✨ Your AI workspace is waiting")
        st.write(
            "Upload your PDF documents above and click "
            "**Process Documents** to start asking questions."
        )

else:

    # Display previous chat
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("📚 View source references"):
                    for source in message["sources"]:
                        st.markdown(
                            f"**{source['source']} — Page {source['page']}**"
                        )
                        st.caption(source["text"][:500])

    # New question
    question = st.chat_input(
        "Ask anything about your uploaded documents..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                with st.spinner("Searching your documents..."):

                    results = retrieve_chunks(
                        question,
                        st.session_state.chunks,
                        st.session_state.index
                    )

                    answer = generate_answer(question, results)

                st.markdown(answer)

                sources = [
                    {
                        "source": result.get("source", "Unknown PDF"),
                        "page": result["page"],
                        "text": result["text"]
                    }
                    for result in results
                ]

                with st.expander("📚 View source references"):
                    for source in sources:
                        st.markdown(
                            f"**{source['source']} — Page {source['page']}**"
                        )
                        st.caption(source["text"][:500])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")

