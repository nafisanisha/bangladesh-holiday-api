from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance
)

from app.config import QDRANT_URL, QDRANT_API_KEY
from app.embedding import VECTOR_SIZE


client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

COLLECTION_NAME = "bd_holidays_pdf"

def create_collection():

    collections = [
        c.name
        for c in client.get_collections().collections
    ]

    if COLLECTION_NAME not in collections:

        client.create_collection(

            collection_name=COLLECTION_NAME,

            vectors_config=VectorParams(

                size=VECTOR_SIZE,

                distance=Distance.COSINE

            )

        )

        print("Collection created")


    else:

        print("Collection already exists")



def test_connection():

    return client.get_collections()

def search_holidays(
        vector,
        limit=5
):

    results = client.query_points(

        collection_name=COLLECTION_NAME,

        query=vector,

        limit=limit,

        with_payload=True

    )

    return results.points