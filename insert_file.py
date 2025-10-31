import os
import uuid
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_qdrant import Qdrant
from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.document_loaders import TextLoader, PyPDFLoader, UnstructuredWordDocumentLoader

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
        print(f"✅ Collection '{COLLECTION_NAME}' créée (size={VECTOR_SIZE}).")
    else:
        print(f"ℹ️ Collection '{COLLECTION_NAME}' déjà existante.")
except Exception as e:
    print(f"❌ Erreur lors de la vérification/création de la collection : {e}")
    exit(1)

# --- Embeddings ---
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

# --- Vectorstore ---
vectorstore = Qdrant(client=client, collection_name=COLLECTION_NAME, embeddings=embeddings)

# --- Ask user for files/folder ---
folder_path = input("📂 Chemin du dossier contenant les fichiers à insérer : ").strip()
if not folder_path or not os.path.exists(folder_path):
    print("❌ Chemin invalide. Sortie.")
    exit(1)

documents = []
for file_path in Path(folder_path).glob("*"):
    try:
        if file_path.suffix.lower() in [".txt"]:
            loader = TextLoader(str(file_path))
        elif file_path.suffix.lower() in [".pdf"]:
            loader = PyPDFLoader(str(file_path))
        elif file_path.suffix.lower() in [".docx", ".doc"]:
            loader = UnstructuredWordDocumentLoader(str(file_path))
        else:
            print(f"⚠️ Format non supporté pour {file_path.name}, ignoré.")
            continue

        loaded_docs = loader.load()
        for d in loaded_docs:
            # Assign a unique UUID if metadata missing
            if not d.metadata.get("id"):
                d.metadata["id"] = str(uuid.uuid4())
            documents.append(d)
        print(f"✅ {file_path.name} chargé avec succès ({len(loaded_docs)} docs).")

    except Exception as e:
        print(f"❌ Erreur lors du chargement de {file_path.name} : {e}")

if not documents:
    print("⚠️ Aucun document valide à insérer. Sortie.")
    exit(0)

# --- Insert into Qdrant ---
try:
    vectorstore.add_documents(documents)
    print(f"✅ {len(documents)} documents insérés dans '{COLLECTION_NAME}'.")
except Exception as e:
    print(f"❌ Erreur lors de l'insertion : {e}")
