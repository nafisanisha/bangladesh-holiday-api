from fastapi import FastAPI

from app.qdrant_service import qdrant_service
from app.routers.search import router as search_router

app = FastAPI(title="Bangladesh Holiday Search API")

qdrant_service.create_collection()

app.include_router(search_router)


@app.get("/")
def home():
    return {"message": "Bangladesh Holiday API Running"}
