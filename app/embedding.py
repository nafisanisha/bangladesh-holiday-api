from sentence_transformers import SentenceTransformer


class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.vector_size = self.model.get_embedding_dimension()

    def create(self, text):
        vector = self.model.encode(text)
        return vector.tolist()


embedding_service = EmbeddingService()
