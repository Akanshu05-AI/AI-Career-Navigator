# AI Career Navigator

### RAG-Based Personalized Learning and Career Guidance Assistant

Developed by Akanshu Goel

AI Consultant & Trainer Intern Assignment — SMARRTIF AI

## Project Overview

AI Career Navigator is a Retrieval-Augmented Generation
(RAG) application designed to help learners transition
into AI, Machine Learning, Data Analytics and Generative AI.

The application retrieves relevant information from a
curated educational knowledge base and uses a locally
hosted language model to generate personalized career
recommendations.

## Problem Statement

Learners from non-technical backgrounds often struggle
to identify relevant technical skills, suitable projects,
learning resources and appropriate career pathways.

Generic AI-generated recommendations may lack structure,
personalization and reliable educational context.

## Proposed Solution

AI Career Navigator combines semantic search with a
local large language model to provide personalized,
context-aware learning and career guidance.

## Key Features

- Personalized learner skill-gap assessment
- Four to eight-week learning roadmaps
- Three supported career pathways
- Practical project recommendations
- Portfolio and interview preparation guidance
- RAG-based career question answering
- Retrieved source inspection
- Downloadable learning roadmaps
- Local LLM execution without a cloud API key

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| LangChain | RAG orchestration |
| FAISS | Vector similarity search |
| Sentence Transformers | Text embeddings |
| Ollama | Local LLM execution |
| Qwen 2.5 1.5B | Response generation |
| Pytest | Automated testing |

## System Architecture

```mermaid
flowchart TD
    A[Curated Knowledge Base] --> B[Document Ingestion]
    B --> C[Text Chunking]
    C --> D[Sentence Transformer Embeddings]
    D --> E[FAISS Vector Store]
    F[Learner Profile or Question] --> G[Query Embedding]
    G --> E
    E --> H[Retrieved Context]
    F --> I[Prompt Construction]
    H --> I
    I --> J[Ollama - Qwen 2.5]
    J --> K[Personalized Recommendations]
    K --> L[Streamlit Interface]
```

## Why Retrieval-Augmented Generation?

RAG was selected because it allows the language model
to use external educational information without
requiring additional model training.

Benefits include:

- Context-aware recommendations
- Easily updated knowledge base
- Reduced dependence on model training data
- Improved transparency through retrieved sources
- Lower computational requirements than fine-tuning

RAG can improve grounding but does not eliminate
hallucinations.

## Knowledge Base

The application uses five curated Markdown documents:

1. ai_ml.md
2. data_analytics.md
3. generative_ai.md
4. projects.md
5. portfolio.md

The documents contain AI-assisted educational content,
learning roadmaps, project recommendations and references
to official technical documentation.

## Technical Methodology

1. Load Markdown documents.
2. Split documents into 700-character chunks.
3. Apply up to 100 characters of chunk overlap.
4. Generate 384-dimensional text embeddings.
5. Store embeddings in a FAISS vector index.
6. Retrieve relevant chunks using semantic similarity.
7. Combine retrieved context with learner information.
8. Generate recommendations using Qwen through Ollama.
9. Display answers and retrieved knowledge sources.

## Installation

Prerequisites:

- Python 3.11 recommended
- Ollama
- Git
- Internet access for initial model downloads

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the language model:

```bash
ollama pull qwen2.5:1.5b
```

Create a .env file containing:

```env
LLM_PROVIDER=ollama
OLLAMA_MODEL=qwen2.5:1.5b
OLLAMA_BASE_URL=http://localhost:11434
```

Build the FAISS vector index:

```bash
python build_index.py
```

Launch the application:

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Testing

Run the automated tests:

```bash
python -m pytest tests/ -v
```

Test areas include:

- Document loading
- Document chunking
- Vector index creation
- Semantic retrieval relevance
- Empty query handling

Record actual test results before submission.

## Real-World Applications

- AI training institutes
- Educational technology platforms
- Career counselling services
- Corporate employee upskilling
- University placement departments
- Learning and development teams

## Limitations

- Limited knowledge base coverage.
- No real-time labour market information.
- Small local LLM may generate inaccurate answers.
- Retrieved sources require human verification.
- Generation speed depends on available hardware.
- Recommendations do not guarantee employment.

## Future Enhancements

- Hybrid keyword and semantic retrieval
- Larger and regularly reviewed knowledge base
- Automated citation verification
- Adaptive learning recommendations
- Learner progress tracking
- Multilingual support
- Integration with verified job market information

## Responsible AI

The application provides educational guidance.
Users should independently verify recommendations.

No model fine-tuning is performed. Pre-trained
embedding and language models are used.

## AI Tools Disclosure

ChatGPT was used to assist with project architecture,
knowledge base drafting, source code generation,
prompt engineering, testing strategy and documentation.

The application uses Ollama and Qwen 2.5 for local
language model inference.

## Author

Akanshu Goel

AI Career Navigator
SMARRTIF AI Internship Selection Assignment