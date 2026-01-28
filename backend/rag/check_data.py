from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# Set the same embedding model used during ingestion
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

# Load the index
storage_context = StorageContext.from_defaults(persist_dir="data/vector_store")
index = load_index_from_storage(storage_context)

print(f"✅ Index loaded successfully")
print(f"📊 Number of documents: {len(index.docstore.docs)}")
print("\n📄 Document details:")

for i, (doc_id, doc) in enumerate(index.docstore.docs.items(), 1):
    source = doc.metadata.get("source", "unknown")
    text_length = len(doc.text)
    preview = doc.text[:200].replace("\n", " ")
    
    print(f"\n{i}. Source: {source}")
    print(f"   Length: {text_length} characters")
    print(f"   Preview: {preview}...")
