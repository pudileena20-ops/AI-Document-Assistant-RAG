from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore

class Retriever:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def retrieve(self, question, top_k=5):
        query_embedding = self.embedding_model.get_embedding(question)

        results = self.vector_store.search(
            query_embedding,
            top_k=top_k
        )

        return results["matches"]