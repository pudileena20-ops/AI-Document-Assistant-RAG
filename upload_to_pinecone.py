from src.loader import DocumentLoader
from src.splitter import TextSplitter
from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore

loader = DocumentLoader()
splitter = TextSplitter()
embedding_model = EmbeddingModel()
vector_store = VectorStore()


text = loader.load_pdf("data/budget_speech.pdf")


chunks = splitter.split_text(text)

print(f"Total Chunks: {len(chunks)}")

vectors = []

for i, chunk in enumerate(chunks):

    embedding = embedding_model.get_embedding(chunk)

    vectors.append({
        "id": str(i),
        "values": embedding.tolist(),
        "metadata": {
            "text": chunk
        }
    })

print("Uploading to Pinecone...")

vector_store.upsert(vectors)

print("Upload Completed Successfully!")