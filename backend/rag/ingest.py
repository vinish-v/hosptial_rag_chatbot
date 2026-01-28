import os
import requests
from bs4 import BeautifulSoup
from llama_index.core import VectorStoreIndex, Document
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core import Settings
from llama_index.vector_stores.faiss import FaissVectorStore
import faiss
from dotenv import load_dotenv

# Load environment variables from .env file in backend directory
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

# Validate API key is set
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please set it in your .env file.")
os.environ["GOOGLE_API_KEY"] = api_key

# Configure Llama 3.2 LLM and free HuggingFace embeddings (runs locally, no API calls)
Settings.llm = Ollama(model="llama3.2:latest", request_timeout=120.0)
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

BASE_URLS = [
    "https://www.kghospital.com/about-us",
    "https://www.kghospital.com/departments",
    "https://www.kghospital.com/contact-us"
]

documents = []

for url in BASE_URLS:
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text(separator=" ", strip=True)
    documents.append(Document(text=text, metadata={"source": url}))

# Create FAISS index
dimension = 768
faiss_index = faiss.IndexFlatL2(dimension)
vector_store = FaissVectorStore(faiss_index=faiss_index)

index = VectorStoreIndex.from_documents(
    documents,
    vector_store=vector_store
)

index.storage_context.persist(persist_dir="data/vector_store")

print("✅ RAG ingestion complete")
print(f"📦 Total documents indexed: {len(documents)}")
print("📍 Vector store location: data/vector_store")

