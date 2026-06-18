import streamlit as st
import os

from src.persona_detector import detect_persona
from src.response_generator import generate_response
from src.escalation import should_escalate
from src.handoff import generate_handoff_summary

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


st.set_page_config(
    page_title="Adsparkx AI Support Agent",
    page_icon="🤖",
    layout="wide"
)

with st.sidebar:
    st.title("🤖 Adsparkx AI")
    st.markdown("---")
    st.write("Persona-Aware Support Agent")
    st.write("RAG + Persona Detection + Escalation")
    
st.title("🤖 Adsparkx AI Support Agent")


@st.cache_resource
def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


vectorstore = load_vectorstore()


query = st.text_area(
    "Enter your support question"
)

if st.button("Submit"):

    if query.strip() == "":
        st.warning("Please enter a question")
        st.stop()

    persona = detect_persona(query)

    results = vectorstore.similarity_search(
        query,
        k=3
    )

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    response = generate_response(
        query=query,
        persona=persona,
        context=context
    )

    escalated = should_escalate(
        query,
        results
    )

    st.subheader("Detected Persona")
    st.info(persona)

    st.subheader("AI Response")
    st.write(response)

    st.subheader("Retrieved Documents")

    for doc in results:
        source = doc.metadata.get("source", "Unknown")
        st.write(os.path.basename(source))

    st.subheader("Escalation Status")

    if escalated:
        st.error("Human Support Required")

        handoff = generate_handoff_summary(
            persona,
            query,
            results
        )

        st.subheader("Handoff Summary")
        st.json(handoff)

    else:
        st.success("No Escalation Needed")