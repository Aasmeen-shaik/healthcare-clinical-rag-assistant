# Healthcare Clinical RAG Assistant

A production-style GenAI backend project that demonstrates clinical document ingestion, text chunking, embeddings, vector storage, and semantic search for healthcare records using Retrieval-Augmented Generation (RAG) concepts.

---

# Project Overview

This project simulates a Healthcare AI Assistant that helps clinicians and healthcare support teams search patient clinical notes intelligently using semantic search and vector databases.

The application demonstrates the core retrieval workflow used in enterprise healthcare GenAI systems before the Large Language Model (LLM) generation layer.

---

# Features

- FastAPI backend APIs
- Clinical document ingestion
- Text chunking pipeline
- Sentence Transformer embeddings
- ChromaDB vector database
- Semantic clinical search
- Swagger API documentation
- Modular service-based architecture
- Production-style project structure

---

# System Workflow

```text
Clinical Question
        |
        v
FastAPI Endpoint
        |
        v
Clinical Document Loader
        |
        v
Text Chunking
        |
        v
Sentence Transformer Embeddings
        |
        v
ChromaDB Vector Database
        |
        v
Semantic Clinical Retrieval
```

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| Sentence Transformers | Embedding generation |
| ChromaDB | Vector database |
| Uvicorn | ASGI server |
| Pydantic | Request validation |

---

# Project Structure

```text
healthcare-clinical-rag-assistant
│
├── app
│   ├── main.py
│   └── services
│       ├── document_loader.py
│       ├── text_splitter.py
│       └── embedding_service.py
│
├── data
│   ├── raw
│   └── vector_db
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Application status |
| `/documents` | GET | Load clinical documents |
| `/chunks` | GET | Split clinical notes into chunks |
| `/store-embeddings` | POST | Store chunks into vector DB |
| `/search` | POST | Semantic search on clinical notes |

---

# Sample Search Request

```json
{
  "question": "What symptoms does the patient report?"
}
```

---

# Sample Search Response

```json
{
  "question": "What symptoms does the patient report?",
  "results": [
    {
      "content": "Patient reports chest pain and mild shortness of breath...",
      "distance": 0.99
    }
  ]
}
```

---

# What This Project Demonstrates

This project demonstrates the foundational architecture behind enterprise healthcare Retrieval-Augmented Generation (RAG) systems:

1. Clinical document ingestion
2. Text chunking
3. Embedding generation
4. Vector storage
5. Semantic retrieval
6. AI-ready healthcare workflows

---

# Future Enhancements

- PDF clinical document upload
- HIPAA-safe architecture layer
- Streamlit frontend UI
- OpenAI integration
- Local LLM integration
- Multi-document retrieval
- JWT authentication
- Docker deployment

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/healthcare-clinical-rag-assistant.git
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python -m uvicorn app.main:app --reload
```

---

# Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Recruiter Keywords

GenAI, Healthcare AI, Clinical NLP, RAG, Retrieval-Augmented Generation, Vector Database, ChromaDB, Embeddings, FastAPI, Python, Semantic Search, AI Backend Engineering

---

# Author

Aasmeen Shaik

AI/ML Engineer | GenAI | RAG | Clinical AI | Python Backend Development