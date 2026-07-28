from sentence_transformers import SentenceTransformer

MODEL = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

VECTOR_SIZE = MODEL.get_embedding_dimension()

def create_embedding(text):

    vector = MODEL.encode(
        text
    )

    return vector.tolist()