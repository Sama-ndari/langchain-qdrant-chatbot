from qdrant_client import QdrantClient
from qdrant_client.http import models

qdrant = QdrantClient(url="http://localhost:6333")
collection_name = input("📁 Nom de la collection : ")
doc_id = input("🆔 ID du document à supprimer : ")

try:
    qdrant.delete(
        collection_name=collection_name,
        points_selector=models.PointIdsList(points=[doc_id])
    )
    print(f"✅ Document avec ID {doc_id} supprimé avec succès !")
except Exception as e:
    print("❌ Erreur lors de la suppression :", e)
