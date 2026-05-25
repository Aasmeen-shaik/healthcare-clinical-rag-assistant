from fastapi import FastAPI
from pydantic import BaseModel

from app.services.document_loader import load_documents
from app.services.text_splitter import split_documents
from app.services.embedding_service import store_chunks, search_chunks
class SearchRequest(BaseModel):
    question: str

app = FastAPI(
    title="Healthcare Clinical RAG Assistant"
)

@app.get("/")
def home():
    return {
        "message": "Healthcare Clinical RAG Assistant Running"
    }

@app.get("/documents")
def get_documents():

    docs = load_documents()

    return {
        "total_documents": len(docs),
        "documents": docs
    }
@app.get("/chunks")
def get_chunks():

    docs = load_documents()

    chunks = split_documents(docs)

    return {
        "total_chunks": len(chunks),
        "chunks": chunks
    }
@app.post("/store-embeddings")
def store_embeddings():

    docs = load_documents()
    chunks = split_documents(docs)

    result = store_chunks(chunks)

    return result


@app.post("/search")
def search_clinical_notes(request: SearchRequest):

    results = search_chunks(request.question)

    return {
        "question": request.question,
        "results": results
    }