# get_all_docs.py
import json
from qdrant_client import QdrantClient
from config import QDRANT_URL, COLLECTION_NAME

def extract_text(payload):
    """Try multiple keys to extract text from payload."""
    if not payload:
        return None
    for k in ("text", "page_content", "content"):
        if k in payload and isinstance(payload[k], str) and payload[k].strip():
            return payload[k].strip()
    meta = payload.get("metadata") or {}
    for k in ("text", "page_content", "content"):
        if k in meta and isinstance(meta[k], str) and meta[k].strip():
            return meta[k].strip()
    for v in payload.values():
        if isinstance(v, str) and v.strip():
            return v.strip()
    return None

def main():
    client = QdrantClient(url=QDRANT_URL)
    try:
        points, _ = client.scroll(collection_name=COLLECTION_NAME, limit=1000)
    except Exception as e:
        print("❌ Erreur Qdrant :", e)
        return

    if not points:
        print(f"⚠️ Aucun document dans '{COLLECTION_NAME}'.")
        return

    print(f"📚 Documents dans '{COLLECTION_NAME}':\n")
    for p in points:
        text = extract_text(p.payload)
        if text:
            print(f"- 🆔 {p.id}\n  Texte: {text}\n")
        else:
            pretty = json.dumps(p.payload, ensure_ascii=False, indent=2)
            print(f"- 🆔 {p.id}\n  Texte introuvable — payload:\n{pretty}\n")

if __name__ == "__main__":
    main()
