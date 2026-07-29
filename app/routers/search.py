from fastapi import APIRouter

from app.embedding import embedding_service
from app.qdrant_service import qdrant_service
from app.search_utils import search_utils


router = APIRouter()


@router.get("/search")
def search(query: str):

    vector = embedding_service.create(query)

    month = search_utils.detect_month(query)

    results = qdrant_service.search(vector, limit=15)

    if month:
        results = [item for item in results if item.payload.get("month") == month]

    matched = search_utils.exact_match(query, results)

    if matched:
        results = matched

    return {
        "query": query,
        "detected_month": month,
        "results": [
            {"score": round(item.score, 3), "holiday": item.payload} for item in results
        ],
    }
