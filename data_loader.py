from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv
from groq import Groq
from groq import APIError
import os
from google import genai

load_dotenv()



embedding_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)




EMBED_MODEL = "gemini-embedding-001"
EMBED_DIM = 3072

splitter = SentenceSplitter(chunk_size=1000, chunk_overlap=200)

def load_and_chunk_pdf(path:str):
    docs = PDFReader().load_data(file =path)
    texts = [d.text for d in docs if getattr(d,"text",None)]
    chunks = []
    for t in texts:
        chunks.extend(splitter.split_text(t))
    return chunks

def embed_texts(texts:list[str]) ->list[list[float]]:
    response = embedding_client.models.embed_content(model = EMBED_MODEL,contents=texts,
                                                     config={"output_dimensionality":EMBED_DIM,"task_type":"RETRIEVAL_DOCUMENT"})
    return [item.values
            for item in response.embeddings]

