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
User Query
↓
FastAPI API
↓
Sentence Transformer Embedding
↓
Qdrant Vector Database
↓
Holiday Search Result


## Technologies

- Python
- FastAPI
- Qdrant
- Sentence Transformers
- PDF Processing

## Project Structure


app/
├── main.py # FastAPI API
├── embedding.py # Text embedding
├── qdrant_service.py # Qdrant operations
├── search_utils.py # Search utilities
├── holiday_data_loader.py
├── holiday_parser.py
├── pdf_loader.py
└── config.py


## Run Project

Install dependencies:

```bash
pip install -r requirements.txt

Run API:

uvicorn app.main:app --reload

API Documentation:

http://127.0.0.1:8000/docs

Example Query
/search?query=December Holiday

Returns relevant holiday information with date and category.

Features
PDF based holiday data processing
Vector embedding generation
Qdrant semantic search
Month based filtering
Holiday name matching
FastAPI REST API