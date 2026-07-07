from langchain.text_splitter import RecursiveCharacterTextSplitter


class TextSplitter:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

    def split_text(self, text):
        return self.splitter.split_text(text)