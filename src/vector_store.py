from pinecone import Pinecone
from config import PINECONE_API_KEY, INDEX_NAME

class VectorStore:

    def __init__(self):
        pc = Pinecone(api_key=PINECONE_API_KEY)
        self.index = pc.Index(INDEX_NAME)

    def upsert(self, vectors):
        self.index.upsert(vectors=vectors)

    def search(self, query_vector, top_k=5):
        return self.index.query(
            vector=query_vector.tolist(),
            top_k=top_k,
            include_metadata=True
        )