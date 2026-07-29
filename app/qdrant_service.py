from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

from app.config import QDRANT_URL, QDRANT_API_KEY
from app.embedding import embedding_service


class QdrantService:
    def __init__(self, vector_size: int):
        self.client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
        self.collection_name = "bd_holidays_pdf"
        self.vector_size = vector_size

    def create_collection(self):
        collections = [c.name for c in self.client.get_collections().collections]

        if self.collection_name not in collections:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size, distance=Distance.COSINE
                ),
            )
            print("Collection created")
        else:
            print("Collection already exists")

    def search(self, vector, limit=5):
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=vector,
            limit=limit,
            with_payload=True,
        )
        return results.points

    def test_connection(self):
        return self.client.get_collections()


qdrant_service = QdrantService(embedding_service.vector_size)
