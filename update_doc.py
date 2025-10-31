from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
from config import QDRANT_URL, COLLECTION_NAME, EMBEDDING_MODEL

qdrant = QdrantClient(url=QDRANT_URL)
model = SentenceTransformer(EMBEDDING_MODEL)

doc_id = input("🆔 ID du document à modifier : ")
new_text = input("✏️ Nouveau texte : ")

try:
    new_vector = model.encode(new_text).tolist()
    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            models.PointStruct(
                id=doc_id,
                vector=new_vector,
                payload={"text": new_text}
            )
        ],
    )
    print(f"✅ Document {doc_id} mis à jour avec succès !")
except Exception as e:
    print("❌ Erreur lors de la mise à jour :", e)
