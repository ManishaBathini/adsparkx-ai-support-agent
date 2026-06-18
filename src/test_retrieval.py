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

query = "I forgot my password"

results = vectorstore.similarity_search(
    query,
    k=3
)

for i, doc in enumerate(results, 1):
    print(f"\nResult {i}")
    print("-" * 50)
    print(doc.page_content[:300])