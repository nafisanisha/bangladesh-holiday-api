# Bangladesh Government Holiday Search API

A FastAPI-based semantic search API for Bangladesh Government Holiday information using Qdrant Vector Database and Sentence Transformer embeddings.

## Overview

This project allows users to search government holidays using natural language queries.

Example:
- December Holiday
- Victory Day
- Chaitra Sankranti

The system extracts holiday data from PDF, creates embeddings, stores them in Qdrant, and retrieves relevant results through FastAPI.

## Architecture

```
User Query → FastAPI API → Sentence Transformer Embedding → Qdrant Vector Database → Holiday Search Result
```

## Technologies

- Python 3.11
- FastAPI
- Qdrant (Cloud)
- Sentence Transformers (all-MiniLM-L6-v2)
- PDF Processing (PyMuPDF)
- Ruff (formatting)
- uv (package management)

## Project Structure

```
app/
├── __init__.py
├── main.py                  # FastAPI app, startup, router include
├── config.py                # Qdrant credentials from .env
├── embedding.py             # EmbeddingService (OOP)
├── qdrant_service.py        # QdrantService (OOP)
├── search_utils.py          # SearchUtils (OOP)
├── holiday_data_loader.py   # Standalone script: PDF → embed → Qdrant
├── holiday_parser.py        # Parse PDF text to structured data
├── pdf_loader.py            # Extract text from PDF
└── routers/
    ├── __init__.py
    └── search.py            # GET /search endpoint
```

## Setup

1. Clone the repo and activate virtual environment:
   ```bash
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

3. Ensure `.env` file has Qdrant credentials:
   ```
   QDRANT_URL=https://your-instance.qdrant.io
   QDRANT_API_KEY=your-api-key
   ```

## Run API

```bash
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

Example query: `/search?query=December Holiday`

## Data Pipeline

Parse the 2026 PDF and upload to Qdrant:
```bash
python -m app.holiday_data_loader
```

## Formatting

```bash
ruff format app\
```

## Features

- PDF-based holiday data processing
- Vector embedding generation (Sentence Transformers)
- Semantic search (Qdrant)
- Month-based filtering
- Holiday name exact matching
- FastAPI REST API
