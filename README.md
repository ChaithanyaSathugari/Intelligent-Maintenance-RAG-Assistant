# Intelligent-Maintenance-RAG-Assistant

An AI-powered Intelligent Maintenance Assistant built using **Retrieval-Augmented Generation (RAG), Python, FastAPI, OpenAI Embeddings, and FAISS Vector Database**.

The application retrieves relevant information from maintenance documents and generates accurate, context-grounded answers to user queries about motors, pumps, and generators using a Large Language Model (LLM).

## Features

- Maintenance document processing
- Text chunking and embeddings
- FAISS vector similarity search
- Context-based question answering
- AI-powered maintenance troubleshooting

## Technologies Used

- Python
- FastAPI
- OpenAI API
- FAISS
- HTML, CSS, JavaScript

## Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Create a `.env` file and configure your API key:

```env
OPENAI_API_KEY=your_api_key
```
