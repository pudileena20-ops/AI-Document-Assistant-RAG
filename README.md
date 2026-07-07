# 🤖 AI Document Assistant (RAG)

An AI-powered Document Assistant that answers questions from PDF documents using Retrieval-Augmented Generation (RAG). The application processes documents, stores embeddings in Pinecone, retrieves relevant context, and generates accurate answers using the Llama model through Groq.

---

## 🚀 Features

- 📄 Upload and process PDF documents
- 🧩 Split documents into chunks
- 🔍 Generate embeddings using Sentence Transformers
- 🗂️ Store and retrieve embeddings with Pinecone
- 🤖 Generate answers using Groq (Llama)
- 💬 Simple and interactive Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pinecone
- Groq
- Sentence Transformers
- LangChain
- PyPDF

---

## 📂 Project Structure

```text
End_to_End_RAG_project/
│
├── data/
├── src/
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retrieve.py
│   ├── llm.py
│   └── rag_pipeline.py
│
├── app.py
├── ui.py
├── upload_to_pinecone.py
├── config.py
├── requirements.txt
└── README.md
```

---

## ▶️ Installation

```bash
git clone https://github.com/your-username/AI-Document-Assistant-RAG.git

cd AI-Document-Assistant-RAG

pip install -r requirements.txt
```

---

## ▶️ Run the Project

Create a `.env` file and add your API keys:

```text
PINECONE_API_KEY=your_api_key
GROQ_API_KEY=your_api_key
```

Upload the document embeddings:

```bash
python upload_to_pinecone.py
```

Start the application:

```bash
streamlit run ui.py
```

---

## 📸 Demo

A demo video is available in this repository.
## 📸 Demo

🎥 [Watch the Demo on LinkedIn](https://www.linkedin.com/posts/leena-pudi-557091298_python-ai-generativeai-ugcPost-7480138188184023040-BeXI/)
---

## 🔮 Future Improvements

- Support multiple PDF documents
- Add source citations
- Add chat history
- Improve UI/UX
- Deploy the application online

---

## 👨‍💻 Author

**Leena**
