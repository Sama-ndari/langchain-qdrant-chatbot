from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

qdrant = QdrantClient(url="http://localhost:6333")
model = SentenceTransformer("all-MiniLM-L6-v2")

collection_name = input("📁 Nom de la collection pour la recherche : ")
query = input("❓ Question à rechercher : ")

query_vector = model.encode(query).tolist()

search_result = qdrant.search(
    collection_name=collection_name,
    query_vector=query_vector,
    limit=3
)

print("🧠 Résultats de la recherche :\n")
for result in search_result:
    print(f"- Score: {result.score:.3f} | Texte: {result.payload['text']}")
