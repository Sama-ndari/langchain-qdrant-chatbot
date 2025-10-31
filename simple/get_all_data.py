from qdrant_client import QdrantClient

qdrant = QdrantClient(url="http://localhost:6333")
collection_name = input("📁 Nom de la collection à afficher : ")

try:
    points, _ = qdrant.scroll(
        collection_name=collection_name,
        limit=1000
    )

    if not points:
        print("⚠️ Aucun point trouvé dans la collection.")
    else:
        print("📋 Données stockées dans Qdrant :\n")
        for point in points:
            point_id = point.id
            text = point.payload.get("text") if point.payload else None
            print(f"- ID: {point_id} | Texte: {text}")

except Exception as e:
    print("❌ Erreur lors de la récupération des points :", e)
