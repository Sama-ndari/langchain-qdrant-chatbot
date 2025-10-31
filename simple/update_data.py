from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer

qdrant = QdrantClient(url="http://localhost:6333")
model = SentenceTransformer("all-MiniLM-L6-v2")
collection_name = input("📁 Nom de la collection : ")

doc_id = input("🆔 ID du document à mettre à jour : ")
new_text = input("✏️ Nouveau texte : ")
new_vector = model.encode(new_text).tolist()

qdrant.upsert(
    collection_name=collection_name,
    points=[models.PointStruct(id=doc_id, vector=new_vector, payload={"text": new_text})]
)

print(f"✅ Document {doc_id} mis à jour !")
