# OES GenAI Sprint

A Dockerized Generative AI application that allows you to query your CV using OpenAI and LangChain.  
This project demonstrates how to:

- Load and split PDF documents into text chunks
- Generate embeddings with OpenAI
- Store and query data using Chroma vector store
- Run a Retrieval-Augmented Generation (RAG) chain for Q&A

---

## Features

- **CV Analysis**: Extract and query your CV content intelligently.
- **RAG Pipeline**: Combines embeddings, vector stores, and a GPT-3.5-based chat model.
- **Dockerized**: Easy deployment in any environment with Docker.
- **Environment Variables**: Securely use OpenAI API keys via `.env`.

---

## Project Structure

```

.
├── app.py # Main RAG pipeline and QA interface
├── vector_db_test.py # Test script for ChromaDB & embeddings
├── llm_test.py # OpenAI chat API testing script
├── Dockerfile # Docker setup for containerizing the app
├── requirements.txt # Python dependencies
├── data/
│ └── Imaad-Fakier-CV-180525-(oes).pdf # Sample CV
└── .env # OpenAI API key (not tracked in Git)

```

---

## Getting Started

1. **Clone the repo**

```bash
git clone https://github.com/YOUR_USERNAME/oes-genai-sprint.git
cd oes-genai-sprint
```

2. **Create `.env` file**

```env
OPENAI_API_KEY=sk-xxxxxx
```

3. **Build Docker image**

```bash
docker build -t genai-app .
```

4. **Run the app in Docker**

```bash
docker run --env-file .env genai-app
```

---

## Dependencies

- Python 3.11+
- OpenAI API
- LangChain & LangChain Community
- ChromaDB
- dotenv, numpy, requests, tiktoken, pypdf

---

## License

MIT License
