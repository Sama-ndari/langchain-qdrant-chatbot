import os
import random
from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from qdrant_client import QdrantClient
from config import QDRANT_URL, COLLECTION_NAME, EMBEDDING_MODEL, VECTOR_SIZE, DISTANCE
from PyPDF2 import PdfReader
from docx import Document as DocxDocument
from pdf2image import convert_from_path
import pytesseract

# --- Settings ---
DATA_FOLDER = "./data_docs"  # Folder containing your documents

# --- Setup Embeddings and Qdrant connection ---
embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
qdrant_client = QdrantClient(QDRANT_URL)

# --- Ensure the collection exists ---
try:
    qdrant_client.get_collection(COLLECTION_NAME)
    print(f"✅ Collection '{COLLECTION_NAME}' already exists.")
except Exception:
    print(f"🆕 Creating new collection '{COLLECTION_NAME}'...")
    qdrant_client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config={"size": VECTOR_SIZE, "distance": DISTANCE},
    )

# --- Helper: Extract text from PDF (with OCR fallback) ---
def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
    except Exception as e:
        print(f"⚠️ Error reading PDF {pdf_path}: {e}")

    if not text.strip():
        print(f"🔍 No text found with PyPDF2, trying OCR on {pdf_path}...")
        try:
            images = convert_from_path(pdf_path)
            for i, img in enumerate(images):
                text += pytesseract.image_to_string(img)
        except Exception as e:
            print(f"❌ OCR failed for {pdf_path}: {e}")

    if text.strip():
        print(f"✅ Extracted text from {pdf_path} ({len(text.split())} words)")
    else:
        print(f"⚠️ No readable text in {pdf_path}")
    return text.strip()

# --- Helper: Extract text from any supported file ---
def extract_text_from_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    elif ext == ".pdf":
        text = extract_text_from_pdf(file_path)

    elif ext == ".docx":
        try:
            doc = DocxDocument(file_path)
            text = "\n".join(p.text for p in doc.paragraphs)
        except Exception as e:
            print(f"⚠️ Error reading DOCX {file_path}: {e}")

    else:
        print(f"⚠️ Unsupported file format: {file_path}")

    return text.strip()

# --- Collect all documents ---
docs = []

if os.path.exists(DATA_FOLDER):
    print(f"📂 Importing documents from '{DATA_FOLDER}'...")
    for root, _, files in os.walk(DATA_FOLDER):
        for file in files:
            path = os.path.join(root, file)
            content = extract_text_from_file(path)
            if content:
                docs.append(Document(page_content=content, metadata={"source": file}))
                print(f"✅ Added {file} ({len(content.split())} words)")
            else:
                print(f"⚠️ Skipped empty or unreadable file: {file}")
else:
    print(f"⚠️ Folder '{DATA_FOLDER}' not found. Skipping file imports.")

# --- Shuffle to mix content order ---
random.shuffle(docs)

# --- Insert into Qdrant --- 
if docs:
    print(f"🚀 Inserting {len(docs)} documents into collection '{COLLECTION_NAME}'...")
    vectorstore = Qdrant.from_documents(
        documents=docs,
        embedding=embedding_model,
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME,
    )
    print("✅ Data inserted successfully into Qdrant!")
else:
    print("⚠️ No documents found to insert.")
