
import json
import faiss
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "rag" / "documents.json"
INDEX_FILE = BASE_DIR / "rag" / "faiss.index"
METADATA_FILE = BASE_DIR / "rag" / "metadata.json"

# Load documents
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    documents = json.load(file)

texts = [doc["text"] for doc in documents]

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embeddings
embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    normalize_embeddings=True
)

embeddings = np.asarray(embeddings, dtype="float32")

# Build FAISS index
index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

# Save index and metadata
faiss.write_index(index, str(INDEX_FILE))

with open(METADATA_FILE, "w", encoding="utf-8") as file:
    json.dump(documents, file, indent=4)

print("FAISS index created successfully!")
print("Documents indexed:", index.ntotal)
print("Embedding dimensions:", embeddings.shape[1])
print("Saved at:", INDEX_FILE)
