import pytest
from langchain_core.documents import Document
from src.ingestion import load_documents, split_documents
from src.retriever import retrieve_documents


def test_documents():
    docs = load_documents()
    assert len(docs) == 5
    assert all(doc.page_content.strip() for doc in docs)


def test_chunking():
    chunks = split_documents(load_documents())
    assert len(chunks) >= 5
    assert all("source" in chunk.metadata for chunk in chunks)


class FakeStore:
    def similarity_search(self, query, k):
        return [Document(page_content=query, metadata={"source": "test.md"})]


def test_retrieval():
    assert retrieve_documents("AI roadmap", FakeStore())[0].metadata["source"] == "test.md"


def test_empty_query():
    with pytest.raises(ValueError):
        retrieve_documents(" ", FakeStore())
