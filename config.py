# config.py

QDRANT_URL = "http://localhost:6333"
COLLECTION_NAME = "docs_opc"

# --- Embedding model ---
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# "gpt-4o-mini" (OpenAI)
# "mistral" (via Ollama)
# "llama3" (via Ollama)
# "gpt-3.5-turbo"
LLM_MODEL = "gpt-4o-mini"

# --- Vector size (dépend du modèle utilisé) ---
VECTOR_SIZE = 384
DISTANCE = "Cosine"

# --- Default bot identity ---
BOT_NAME = "OPC-Bot"
BOT_DESCRIPTION = "Un assistant intelligent pour répondre aux questions internes d'OPC."
