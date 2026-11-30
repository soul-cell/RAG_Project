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
| RAG Components | LlamaIndex (PDF reader, sentence splitter) |
| Vector Database | Qdrant |
| LLM | `openai/gpt-oss-120b` on Groq |
| Backend | FastAPI, Uvicorn |
| Frontend | Streamlit |
| Embeddings | Gemini Embeddings |
| Dependency Management | uv |

## Prerequisites

Before running the application, ensure you have:

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Node.js](https://nodejs.org/) (provides `npx`, used to run the Inngest Dev Server)
- A [Groq API key](https://console.groq.com/keys)
- A [Gemini API key](https://aistudio.google.com/apikey)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/soul-cell/RAG_Project.git
cd RAG_Project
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

Copy the example file to create `.env` in the project root:

```bash
# macOS / Linux
cp .env.example .env

# Windows
copy .env.example .env
```

Then replace the placeholders with your API keys:

```env
API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

- `API_KEY` is your **Groq** API key, used to generate answers.
- `GEMINI_API_KEY` is used to create embeddings.

### 5. Run the Application

Open **three separate terminals** in the project root and keep all of them running.

**Terminal 1: FastAPI backend**

```bash
uv run uvicorn main:app --reload
```

**Terminal 2: Inngest Dev Server**

```bash
npx inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest --no-discovery
```

**Terminal 3: Streamlit UI**

```bash
uv run streamlit run app.py
```

### 6. Use the Application

1. Open the Streamlit UI at http://localhost:8501.
2. Upload a PDF.
3. Open the Inngest dashboard at http://localhost:8288 and check that the ingestion run has completed.
4. Enter a question, choose how many chunks to retrieve, and click **Ask**.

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



## Author

Developed as a hands-on project to explore Retrieval-Augmented Generation, vector databases, LLM integration, and asynchronous workflow orchestration.