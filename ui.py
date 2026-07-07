import streamlit as st
from src.rag_pipeline import RAGPipeline

st.set_page_config(
    page_title=" AI Document Assistant",
    page_icon="📄",
    layout="centered"
)

@st.cache_resource
def load_rag():
    return RAGPipeline()

rag = load_rag()

st.title("📄 AI Document Assistant ")
st.caption("Ask questions about your document using AI")

st.divider()

question = st.text_area(
    "Enter your question",
    height=100,
    placeholder="Example: Who is presenting the budget?"
)

col1, col2 = st.columns([1, 4])

with col1:
    ask = st.button("🚀 Ask")

with col2:
    if st.button("🗑 Clear"):
        st.rerun()

st.divider()

if ask:

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating answer..."):
            answer = rag.ask(question)

        st.subheader("Answer")
        st.success(answer)

st.divider()

st.caption("🟢 Powered by Groq + Pinecone + Sentence Transformers")