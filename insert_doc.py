from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_qdrant import Qdrant
from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
import uuid

from config import QDRANT_URL, COLLECTION_NAME, EMBEDDING_MODEL, VECTOR_SIZE, DISTANCE

# --- Connect to Qdrant ---
try:
    client = QdrantClient(url=QDRANT_URL)
except Exception as e:
    print(f"❌ Impossible de se connecter à Qdrant : {e}")
    exit(1)

# --- Create collection if not exists ---
try:
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=VECTOR_SIZE, distance=models.Distance.COSINE),
        )
        print(f"✅ Collection '{COLLECTION_NAME}' créée avec vector par défaut (size={VECTOR_SIZE}).")
    else:
        print(f"ℹ️ Collection '{COLLECTION_NAME}' déjà existante.")
except Exception as e:
    print(f"❌ Erreur lors de la vérification/création de la collection : {e}")
    exit(1)

# --- Embeddings ---
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

# --- Vectorstore ---
vectorstore = Qdrant(client=client, collection_name=COLLECTION_NAME, embeddings=embeddings)

# --- Prepare documents ---
print("ℹ️ Entrez vos textes à insérer. Tapez 'DONE' quand vous avez fini.\n")
documents = []
while True:
    text = input("🆕 Texte : ").strip()
    if text.upper() == "DONE":
        break
    if not text:
        print("⚠️ Texte vide, ignoré.")
        continue
    doc = Document(page_content=text, metadata={"id": str(uuid.uuid4())})
    documents.append(doc)

if not documents:
    print("⚠️ Aucun document à insérer. Sortie.")
    exit(0)

# --- Insert documents ---
try:
    vectorstore.add_documents(documents)
    print(f"✅ {len(documents)} documents insérés avec succès dans '{COLLECTION_NAME}'.")
except Exception as e:
    print(f"❌ Erreur lors de l'insertion : {e}")
