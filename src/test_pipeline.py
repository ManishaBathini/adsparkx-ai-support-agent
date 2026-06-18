from persona_detector import detect_persona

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

print("\n" + "=" * 50)
print("DETECTED PERSONA")
print("=" * 50)
print(persona)

print("\n" + "=" * 50)
print("RETRIEVED DOCUMENTS")
print("=" * 50)

for i, doc in enumerate(results, 1):
    source = doc.metadata.get("source", "Unknown")

    print(f"\nResult {i}")
    print("Source:", source)
    print(doc.page_content[:250])