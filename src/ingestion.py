from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import (
    KNOWLEDGE_BASE_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def load_documents():
    """Load Markdown files from the knowledge base."""

    documents = []

    for file_path in sorted(
        KNOWLEDGE_BASE_DIR.glob("*.md")
    ):
        content = file_path.read_text(
            encoding="utf-8-sig"
        )

        if not content.strip():
            continue

        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name,
                "topic": file_path.stem
            }
        )

        documents.append(document)

    if not documents:
        raise ValueError(
            "No non-empty Markdown documents found."
        )

    return documents


def split_documents(documents):
    """Split documents into overlapping text chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n## ", "\n\n", "\n", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = index

    return chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = split_documents(documents)

    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")

    print("\nSample chunk:")
    print(chunks[0].page_content)

    print("\nMetadata:")
    print(chunks[0].metadata)