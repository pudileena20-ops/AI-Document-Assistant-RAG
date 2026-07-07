from src.rag_pipeline import RAGPipeline

rag = RAGPipeline()

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = rag.ask(question)

    print("\nAnswer:")
    print(answer)