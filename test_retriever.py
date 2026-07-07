from src.retriever import Retriever

retriever = Retriever()

results = retriever.retrieve("Who is presenting the budget?")

for i, result in enumerate(results):
    print("=" * 50)
    print(f"Result {i+1}")
    print(result["metadata"]["text"])