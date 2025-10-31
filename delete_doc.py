from qdrant_client import QdrantClient
from qdrant_client.http import models
from config import QDRANT_URL, COLLECTION_NAME

qdrant = QdrantClient(url=QDRANT_URL)

doc_id = input("🆔 ID du document à supprimer : ")

try:
    qdrant.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.PointIdsList(points=[doc_id])
    )
    print(f"✅ Document avec ID {doc_id} supprimé avec succès !")
except Exception as e:
    print("❌ Erreur lors de la suppression :", e)
