from fastapi import FastAPI
from app.embedding import create_embedding
from app.qdrant_service import search_holidays
from app.search_utils import detect_month, exact_match


app = FastAPI(
    title="Bangladesh Holiday Search API"
)

@app.get("/")
def home():

    return {
        "message": "Bangladesh Holiday API Running"
    }

@app.get("/search")
def search(query: str):

    vector = create_embedding(query)

    month = detect_month(query)

    results = search_holidays(
        vector,
        limit=15
    )

    if month:

        results = [
            item
            for item in results
            if item.payload.get("month") == month
        ]

    matched = exact_match(
        query,
        results
    )


    if matched:
        results = matched

    return {

        "query": query,

        "detected_month": month,

        "results": [

            {
                "score": round(item.score,3),
                "holiday": item.payload
            }


            for item in results

        ]

    }