
# FinTech RAG Assistant

An AI-powered FinTech Customer Support Assistant built using Retrieval-Augmented Generation (RAG). It answers customer questions using FinBase knowledge-base PDF documents and provides source references.

## Project Overview

The application allows customers to ask questions about financial services such as Fixed Deposits, UPI payments, Credit Cards, Savings Accounts, Personal Loans, and KYC.

It retrieves relevant information from PDF documents using semantic search and generates grounded answers using Google's Gemini API.

## Features

- PDF document ingestion and text extraction
- Text chunking and metadata management
- Sentence Transformer embeddings
- ChromaDB vector database
- Hybrid document retrieval
- Gemini-powered answer generation
- Source citations with PDF filename and page number
- FastAPI backend
- React frontend
- Evaluation of RAG responses

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, Vite |
| LLM | Google Gemini API |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| Environment | Python dotenv |
| Testing | Pytest |

## Project Structure

```text
FinTech-RAG-Assistant/
│
├── backend/
│   └── app/
│       ├── routes/
│       ├── schemas/
│       ├── services/
│       │   ├── ingestion.py
│       │   ├── chunking.py
│       │   ├── vector_store.py
│       │   ├── retrieval.py
│       │   └── rag_pipeline.py
│       ├── evaluation/
│       │   └── evaluate.py
│       └── main.py
│
├── frontend/
│   └── src/
│
├── data/
│   └── pdfs/
│
├── tests/
├── vector_db/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FinTech-RAG-Assistant
```

### 2. Create and activate virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file to GitHub.

### 5. Build the knowledge base

Run the project's ingestion and vector database setup scripts to extract, chunk, embed, and store the PDF documents.

### 6. Start the backend

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Backend API:
http://127.0.0.1:8000

Swagger documentation:
http://127.0.0.1:8000/docs

### 7. Start the frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend:
http://localhost:5173

## Sample Questions

- What are the benefits of fixed deposits?
- What is the minimum amount required to open a fixed deposit?
- My UPI transaction failed but money was deducted. When will I receive a refund?
- What documents are accepted for KYC verification?

## Evaluation

The project includes an evaluation script to test retrieval and answer generation.

Run:

```powershell
python -m backend.app.evaluation.evaluate
```

Latest evaluation:

- Total test cases: 4
- Passed: 4
- Failed: 0
- Evaluation accuracy: 100%

This result is based on the four implemented evaluation test cases.

## Important Notes

- Answers are generated using retrieved knowledge-base content.
- Source PDF filenames and page numbers are returned with answers.
- If information is unavailable in the retrieved documents, the assistant is instructed to abstain.
- The vector database is generated locally and is not included in GitHub.

## Future Enhancements

- Expand evaluation with more test questions.
- Improve retrieval accuracy and ranking.
- Deploy the application to cloud hosting.
- Add conversation history and user authentication.

## Author

FinTech RAG Assistant Project