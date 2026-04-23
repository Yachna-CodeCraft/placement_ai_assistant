import streamlit as st
from rag_pipeline import build_rag

st.title("Placement AI Assistant")

pdfs = ["data/dsa.pdf", "data/dbms.pdf"]

if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None

if st.button("Build Knowledge Base"):
    st.write("BUTTON CLICKED ✅")  # IMPORTANT DEBUG

    with st.spinner("Processing documents..."):
        st.session_state.qa_chain = build_rag(pdfs)

    st.success("System Ready!")
if st.session_state.qa_chain:
    query = st.text_input("Ask a question")

    if query:
        docs = st.session_state.qa_chain.invoke(query)

        st.write("### Top Results")

        for doc in docs:
            st.write(doc.page_content[:300])  # preview
            st.write("---")