# PDF Question Answering – RAG Application

A PDF-based Question Answering application built using **Retrieval-Augmented Generation (RAG)**, **LlamaIndex**, and **Inngest**.

Upload PDF documents and ask questions based on their content. The application retrieves relevant document chunks using vector similarity search and generates context-aware answers using an LLM.

## Features

- Upload PDF documents.
- Extract and process PDF content.
- Generate embeddings for document chunks.
- Store and retrieve embeddings using Qdrant.
- Perform semantic similarity search.
- Generate context-aware answers using an LLM.
- Retrieve relevant document sources along with answers.
- Use Inngest for workflow orchestration.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Workflow Orchestration | Inngest |
| RAG Framework | LlamaIndex |
| Vector Database | Qdrant |
| LLM | Gemini / Configured LLM provider |
| Embeddings | Gemini Embeddings |
| Dependency Management | uv |

## Prerequisites

Before running the application, ensure you have:

- Python installed
- [uv](https://docs.astral.sh/uv/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- API keys required by the application

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/soul-cell/RAG_Project.git
cd rag-application
```

### 2. Start Qdrant Vector Database

This application uses Qdrant as its vector database.

Make sure Docker Desktop is running and execute:

```bash
docker compose up -d
```

Qdrant will be available at:

- Dashboard: http://localhost:6333/dashboard
- REST API: http://localhost:6333

The application uses the following default Qdrant configuration:

- URL: `http://localhost:6333`
- Collection: `docs`
- Vector Dimension: `3072`

### 3. Install Dependencies

Install project dependencies using uv:

```bash
uv sync
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Use the following template:

```env
API_KEY=your_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholders with your actual API keys.

### 5. Run the Application

```bash
uv run uvicorn main:app --reload
npx inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest --no-discovery
uv run streamlit run app.py
```

## Qdrant Management

To stop the Qdrant container:

```bash
docker compose down
```

To stop Qdrant and remove its persisted data:

```bash
docker compose down -v
```

**Note:** Removing the volume will permanently delete the locally stored vector data.

## Project Workflow

1. Upload a PDF document.
2. Extract text and split it into smaller chunks.
3. Generate embeddings for the extracted chunks.
4. Store embeddings and metadata in Qdrant.
5. Submit a question about the uploaded document.
6. Convert the question into an embedding.
7. Retrieve the most relevant document chunks.
8. Pass the retrieved context to the LLM.
9. Generate an answer along with relevant sources.

## Future Improvements

- Support multiple document formats.
- Add conversation history.
- Improve retrieval accuracy through reranking.
- Add document-level filtering.
- Support multiple users and document collections.

## Author

Developed as a hands-on project to explore Retrieval-Augmented Generation, vector databases, LLM integration, and asynchronous workflow orchestration.