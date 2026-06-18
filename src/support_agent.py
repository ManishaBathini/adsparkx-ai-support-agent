from escalation import should_escalate
from handoff import generate_handoff_summary

from persona_detector import detect_persona
from response_generator import generate_response

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)


query = input("Enter your question: ")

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

handoff_summary = None

if escalated:
    handoff_summary = generate_handoff_summary(
        persona,
        query,
        results
)

print("\n" + "=" * 60)
print("PERSONA")
print("=" * 60)
print(persona)

print("\n" + "=" * 60)
print("AI RESPONSE")
print("=" * 60)
print(response)

print("\n" + "=" * 60)
print("ESCALATION STATUS")
print("=" * 60)

print(escalated)

if escalated:
    print("\n" + "=" * 60)
    print("HANDOFF SUMMARY")
    print("=" * 60)

    print(handoff_summary)