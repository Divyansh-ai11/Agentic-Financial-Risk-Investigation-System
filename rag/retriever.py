
import json
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

INDEX_FILE = BASE_DIR / "rag" / "faiss.index"
METADATA_FILE = BASE_DIR / "rag" / "metadata.json"

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index(str(INDEX_FILE))

with open(METADATA_FILE, "r", encoding="utf-8") as file:
    documents = json.load(file)


def retrieve_documents(query, top_k=3):

    query_vector = model.encode(
        [query],
        normalize_embeddings=True
    )

    scores, indices = index.search(query_vector, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        results.append({
            "similarity": float(score),
            "document": documents[idx]
        })

    return results


if __name__ == "__main__":

    query = "Transactions with unusual amounts and unfamiliar devices"

    results = retrieve_documents(query)

    for result in results:
        print("\nSimilarity:", round(result["similarity"], 3))
        print(result["document"]["text"])
