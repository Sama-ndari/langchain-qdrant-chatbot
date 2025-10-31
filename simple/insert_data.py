from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
import uuid

# Connexion à Qdrant
qdrant = QdrantClient(url="http://localhost:6333")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Nom de la collection
collection_name = input("📁 Nom de la collection pour l'insertion : ")

# Vérifier ou créer la collection
if not qdrant.collection_exists(collection_name):
    qdrant.create_collection(
        collection_name=collection_name,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
    )

# Tes documents
documents = [
    "ASYST est une entreprise de développement logiciel basée à Bujumbura.",
    "Notre politique de congé permet 20 jours de congé annuel par employé.",
    "Le service technique d’ASYST gère les déploiements cloud et la cybersécurité.",
    "ASYST a été fondée en 2020 par des ingénieurs passionnés.",
    "Les employés d’ASYST peuvent télétravailler jusqu’à 3 jours par semaine.",
]

# Création des vecteurs
vectors = model.encode(documents).tolist()

# Insertion dans Qdrant
qdrant.upsert(
    collection_name=collection_name,
    points=[
        models.PointStruct(
            id=str(uuid.uuid4()),
            vector=vectors[i],
            payload={"text": documents[i]},
        )
        for i in range(len(documents))
    ],
)

print("✅ Données insérées dans Qdrant avec succès !")
