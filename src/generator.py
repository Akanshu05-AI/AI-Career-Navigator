from functools import lru_cache

from langchain_ollama import ChatOllama

from config import OLLAMA_MODEL, OLLAMA_BASE_URL, TEMPERATURE
from src.retriever import retrieve_documents
from src.prompts import ROADMAP_PROMPT, QA_PROMPT


@lru_cache(maxsize=1)
def get_llm():
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=TEMPERATURE,
        num_ctx=8192,
        num_predict=2048,
    )


def format_context(documents):
    return "\n\n".join(
        f"[Source {i}: {doc.metadata.get('source', 'Unknown')}]\n{doc.page_content}"
        for i, doc in enumerate(documents, start=1)
    )


def get_sources(documents):
    return list(dict.fromkeys(
        doc.metadata.get("source", "Unknown") for doc in documents
    ))


def generate_roadmap(profile, vector_store):
    queries = [
        f"{profile['career_goal']} roadmap prerequisites {profile['skills']}",
        f"{profile['career_goal']} practical project recommendations",
        "GitHub LinkedIn resume portfolio interview preparation",
    ]

    documents = []
    seen_chunks = set()
    for query in queries:
        for document in retrieve_documents(query, vector_store, k=3):
            identifier = (
                document.metadata.get("source"),
                document.metadata.get("chunk_id"),
            )
            if identifier not in seen_chunks:
                seen_chunks.add(identifier)
                documents.append(document)

    response = (ROADMAP_PROMPT | get_llm()).invoke({
        **profile,
        "context": format_context(documents),
    })
    return {
        "answer": response.content,
        "sources": get_sources(documents),
        "documents": documents,
    }


def answer_question(question, vector_store):
    documents = retrieve_documents(question, vector_store)
    response = (QA_PROMPT | get_llm()).invoke({
        "question": question,
        "context": format_context(documents),
    })
    return {
        "answer": response.content,
        "sources": get_sources(documents),
        "documents": documents,
    }
