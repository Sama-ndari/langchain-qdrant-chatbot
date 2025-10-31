# query_doc.py
from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from config import QDRANT_URL, COLLECTION_NAME, EMBEDDING_MODEL

try:
    # --- Connect & embeddings ---
    qdrant = QdrantClient(url=QDRANT_URL)
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectorstore = Qdrant(
        client=qdrant,
        collection_name=COLLECTION_NAME,
        embeddings=embeddings,
        content_payload_key="page_content",
    )

    query = input("🔎 Pose une question : ").strip()
    if not query:
        print("⚠️ Question vide — sortie.")
        exit(1)

    results = vectorstore.similarity_search(query, k=3)
    if not results:
        print("⚠️ Aucun résultat trouvé.")
    else:
        print("\n🧠 Résultats :\n")
        for r in results:
            print(f"- {r.page_content}")

except Exception as e:
    print("❌ Erreur lors de la recherche :", e)
