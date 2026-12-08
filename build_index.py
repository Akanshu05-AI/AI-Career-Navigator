from src.retriever import create_vector_store

if __name__ == "__main__":
    store = create_vector_store()
    print(f"FAISS database created with {store.index.ntotal} indexed chunks.")
