from src.retriever import Retriever
from src.llm import LLM


class RAGPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.llm = LLM()

    def ask(self, question):
        results = self.retriever.retrieve(question)

        context = "\n\n".join(
            [result["metadata"]["text"] for result in results]
        )

        return self.llm.generate(context, question)