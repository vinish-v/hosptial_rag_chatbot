from llama_index.core import StorageContext, load_index_from_storage
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import Settings
from rag.prompt import RAG_PROMPT

llm = Ollama(model="llama3.2:latest", request_timeout=120.0)
Settings.llm = llm
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

storage_context = StorageContext.from_defaults(
    persist_dir="rag/data/vector_store"
)
index = load_index_from_storage(storage_context)

query_engine = index.as_query_engine(
    similarity_top_k=3,
    text_qa_template=RAG_PROMPT
)

def ask_rag(question: str):
    response = query_engine.query(question)
    return str(response)
