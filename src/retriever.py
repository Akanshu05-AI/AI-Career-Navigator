from functools import lru_cache
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL, VECTOR_STORE_DIR, TOP_K
from src.ingestion import load_documents, split_documents

@lru_cache(maxsize=1)
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL, model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

def create_vector_store():
    chunks = split_documents(load_documents())
    if not chunks:
        raise ValueError("No document chunks")
    store = FAISS.from_documents(chunks, get_embeddings())
    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)
    store.save_local(str(VECTOR_STORE_DIR))
    return store

def load_vector_store():
    if not (VECTOR_STORE_DIR / "index.faiss").exists() or not (VECTOR_STORE_DIR / "index.pkl").exists():
        return create_vector_store()
    # Only deserialize index files generated locally by this project.
    return FAISS.load_local(str(VECTOR_STORE_DIR), get_embeddings(), allow_dangerous_deserialization=True)

def retrieve_documents(query, vector_store, k=TOP_K):
    if not query or not query.strip():
        raise ValueError("Query cannot be empty")
    return vector_store.similarity_search(query, k=k)
