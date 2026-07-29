from fastapi import FastAPI

from app.routers.search import router as search_router


app = FastAPI(
    title="Bangladesh Holiday Search API"
)

app.include_router(search_router)

@app.get("/")
def home():

    return {
        "message": "Bangladesh Holiday API Running"
    }
