from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_community.document_loaders import (
    DirectoryLoader,
    TextLoader,
    PyPDFLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_documents():

    md_loader = DirectoryLoader(
        "data",
        glob="**/*.md",
        loader_cls=TextLoader
    )

    pdf_loader = DirectoryLoader(
        "data",
        glob="**/*.pdf",
        loader_cls=PyPDFLoader
    )

    md_docs = md_loader.load()
    pdf_docs = pdf_loader.load()

    documents = md_docs + pdf_docs

    print(f"Loaded {len(documents)} documents")

    return documents


def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    return chunks

def create_vectorstore(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local("vectorstore")

    print("Vector database created successfully")

    return vectorstore

if __name__ == "__main__":
    docs = load_documents()
    chunks = chunk_documents(docs)

    vectorstore = create_vectorstore(chunks)

    print("Setup completed")