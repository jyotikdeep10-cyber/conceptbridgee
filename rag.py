from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os

BOOKS = {
    "ravish_singh": "books/ravish_singh.pdf",
    "sadiku": "books/sadiku.pdf",
    "sk_bhattacharya": "books/sk_bhattacharya.pdf"
}

def load_books():
    print("📚 Loading your books...")
    all_docs = []
    
    for name, path in BOOKS.items():
        print(f"  Loading {name}...")
        loader = PyPDFLoader(path)
        docs = loader.load()
        for doc in docs:
            doc.metadata["book"] = name
        all_docs.extend(docs)
        print(f"  ✅ {len(docs)} pages loaded!")
    
    return all_docs

def create_vectorstore():
    docs = load_books()
    
    print("\n✂️ Splitting into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)
    print(f"✅ {len(chunks)} chunks created!")
    
    print("\n🧠 Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    
    vectorstore = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory="./chroma_db"
    )
    print("✅ Vectorstore created!")
    return vectorstore

def search_books(query, k=3):
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
    results = vectorstore.similarity_search(query, k=k)
    return results

if __name__ == "__main__":
    create_vectorstore()