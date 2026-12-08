import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
VECTOR_STORE_DIR = BASE_DIR / "vector_store"

LLM_PROVIDER = "ollama"

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL", "qwen2.5:1.5b"
)

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL", "http://localhost:11434"
)

EMBEDDING_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)

CHUNK_SIZE = 700
CHUNK_OVERLAP = 100
TOP_K = 4

TEMPERATURE = 0.3

APP_TITLE = "AI Career Navigator"

APP_DESCRIPTION = (
    "RAG-Based Personalized Learning "
    "and Career Guidance Assistant"
)