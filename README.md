# AI Career Navigator V2.0

**A local, Retrieval-Augmented Generation (RAG) powered career guidance assistant.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Ollama](https://img.shields.io/badge/Inference-Ollama-black)
![FAISS](https://img.shields.io/badge/Vector_Search-FAISS-purple)
![Tests](https://img.shields.io/badge/Tests-4%2F4_passed-green)

Developed by **Akanshu Goel** for the SMARRTIF AI — AI Consultant & Trainer Intern assignment (Task 1, Generative AI / RAG).

## Overview

AI Career Navigator helps learners identify technical skill gaps, explore career pathways, create personalised learning roadmaps and discover practical portfolio projects. It combines a curated educational knowledge base, semantic retrieval and a locally hosted language model without requiring a cloud LLM API key.

## Problem Statement

Learners transitioning into AI and Data Analytics often encounter fragmented learning resources and generic recommendations. Beginners may struggle to identify prerequisites, prioritise skills and choose practical projects aligned with their career goals.

## Proposed Solution

The application accepts a learner's educational background, existing skills, target career pathway, weekly study time and preferred duration. Relevant educational content is retrieved from a FAISS vector index and supplied to Qwen through Ollama to generate contextual recommendations.

## Key Features

- Interactive dashboard and career pathway exploration.
- Personalised 4–8 week learning roadmaps.
- Skill-gap identification and practical project recommendations.
- Career assistant for technical learning and portfolio questions.
- Semantic retrieval from curated educational documents.
- Local language model inference without a cloud API key.
- Inspection of retrieved source documents.
- Automated retrieval pipeline tests.

## Supported Career Pathways

| Pathway | Core topics |
|---|---|
| AI and Machine Learning | Python, statistics, Pandas, scikit-learn |
| Data Analytics | SQL, Excel, Python, Power BI |
| Generative AI | LLMs, RAG, LangChain, AI agents |

## Why Generative AI and RAG?

Generative AI enables flexible explanations and personalised learning plans rather than fixed templates. RAG provides relevant domain-specific context at inference time, reduces reliance on pretrained knowledge alone and allows educational content to be updated without retraining the language model. Retrieval does not eliminate hallucinations, so generated recommendations should be reviewed.

## System Architecture

```mermaid
flowchart TD
    A[Curated Markdown Knowledge Base] --> B[Document Ingestion]
    B --> C[Text Chunking]
    C --> D[MiniLM Embeddings]
    D --> E[(FAISS Vector Index)]
    F[Learner Profile or Career Question] --> G[Query Embedding]
    G --> H[Semantic Retrieval]
    E --> H
    H --> I[Retrieved Context and Prompt]
    F --> I
    I --> J[Qwen 2.5 via Ollama]
    J --> K[Roadmap or Career Answer]
    K --> L[Streamlit Interface]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12.7 | Application development |
| Streamlit | Interactive user interface |
| LangChain | RAG orchestration |
| FAISS | Vector similarity search |
| Sentence Transformers / all-MiniLM-L6-v2 | Document and query embeddings |
| Ollama | Local model inference |
| Qwen 2.5 1.5B | Response generation |
| Pytest | Automated testing |

## Project Structure

```text
AI-Career-Navigator/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── knowledge_base/
│   ├── ai_ml.md
│   ├── data_analytics.md
│   ├── generative_ai.md
│   ├── projects.md
│   └── portfolio.md
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── retriever.py
│   ├── generator.py
│   └── prompts.py
├── tests/
│   └── test_retriever.py
└── vector_store/       # Local generated index
```

## Installation and Usage

### Prerequisites

- Python 3.12 (tested with 3.12.7)
- Git
- [Ollama](https://ollama.com/download)
- Internet access for initial dependency and model downloads

### 1. Clone the repository

Copy the repository's clone URL from GitHub, then run `git clone` with that URL and enter the cloned project directory.

### 2. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Download the local language model

```powershell
ollama pull qwen2.5:1.5b
ollama list
```

Ensure Ollama is running. If its server is not already running, start `ollama serve` in a separate terminal.

### 4. Configure the environment

If using the project's environment template, copy it to `.env` and verify the local model settings:

```dotenv
LLM_PROVIDER=ollama
OLLAMA_MODEL=qwen2.5:1.5b
OLLAMA_BASE_URL=http://localhost:11434
```

### 5. Start the application

```powershell
python -m streamlit run app.py
```

Open http://localhost:8501 in a browser. If the index is missing, follow the project's ingestion procedure to build it from the knowledge base before using retrieval.

## Application Workflow

1. Select a career pathway and enter the learner profile.
2. Specify weekly study hours and roadmap duration.
3. Convert the query into an embedding and retrieve relevant knowledge chunks.
4. Combine retrieved context with the generation prompt.
5. Generate a personalised roadmap or career answer using the local model.
6. Review the output and retrieved documents.

## Knowledge Base Statistics

| Metric | Current prototype |
|---|---:|
| Knowledge documents | 5 |
| Indexed chunks | 19 |
| Career pathways | 3 |
| Roadmap duration | 4–8 weeks |

These values describe the demonstrated version and may change when documents are updated.

## Testing and Evaluation

Run the automated tests from the project root:

```powershell
python -m pytest -v
```

| Test | Result |
|---|---|
| test_documents | PASSED |
| test_chunking | PASSED |
| test_retrieval | PASSED |
| test_empty_query | PASSED |

Observed test run: **4 passed, 1 warning in 12.51 seconds** on Windows with Python 3.12.7.

All four existing automated tests passed. The developer also reported successful manual application operation. The warning concerns the deprecation of `langchain-community`; dependency migration is a future maintenance task. The test pass rate does not measure factual accuracy, retrieval precision or overall generated-answer quality. These require separate evaluation.

## Application Screenshots

<!-- Add dashboard, career pathways, roadmap form, generated roadmap, assistant response, architecture and test results screenshots before final submission. -->

## Real-World Applications

- AI training and educational institutes.
- University career guidance departments.
- Educational technology platforms.
- Corporate employee upskilling and learning programmes.
- Career consulting services.

## Current Limitations

- The knowledge base is limited and does not contain live job-market data.
- Generated answers may contain inaccuracies.
- Retrieved documents do not guarantee claim-level citations.
- Recommendations may include topics from adjacent career pathways.
- Chat history is displayed but is not passed to the model.
- Learning progress is not stored permanently.
- Response speed depends on local hardware.
- Recommendations do not guarantee employment.

## Future Enhancements

- Career-specific retrieval and hybrid keyword/vector search.
- Structured skill-gap visualisation and progress tracking.
- PDF roadmap export.
- Automated retrieval and answer-quality evaluation.
- Conversation-aware responses and multilingual support.
- Migration away from deprecated dependencies.

## AI Tools Disclosure

ChatGPT assisted with project architecture, knowledge base drafting, code development, prompt engineering, UI design, testing strategy and documentation. Ollama and Qwen provide local language model inference, while Sentence Transformers generates document and query embeddings.

## Developer

**Akanshu Goel**  
Project: AI Career Navigator V2.0  
Category: Generative AI / RAG Application  
Assignment: SMARRTIF AI — AI Consultant & Trainer Intern
