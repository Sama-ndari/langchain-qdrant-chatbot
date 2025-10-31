# LangChain Qdrant Chatbot

This project is a Python-based chatbot that uses a Retrieval-Augmented Generation (RAG) architecture. It leverages LangChain to orchestrate the process, Qdrant as the vector store for efficient document retrieval, and a large language model (LLM) like GPT-4o-mini to generate answers.

## Features

- **Conversational AI**: Engages in natural language conversations.
- **Document Retrieval**: Retrieves relevant information from a collection of documents stored in a Qdrant vector database.
- **Extensible**: Easily configured to use different embedding models and LLMs.
- **Data Management**: Includes scripts to insert, update, delete, and view documents in the vector store.

## Project Structure

```
.venv/
__pycache__/
asyst_chatbot.py
config.py
data_docs/
delete_doc.py
docker-compose.yaml
get_all_docs.py
insert_doc.py
insert_file.py
qdrant_storage/
query_langchain.py
requirements.txt
seed_data.py
simple/
update_doc.py
```

## Getting Started

### Prerequisites

- Python 3.8+
- Docker (for running Qdrant)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone <your-repo-url>
    cd langchain-qdrant-chatbot
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Start the Qdrant service using Docker:**

    ```bash
    docker-compose up -d
    ```

5.  **(Optional) Seed the database:**

    If you have initial data to load into Qdrant, you can use the provided scripts:

    ```bash
    python seed_data.py
    ```

### Running the Chatbot

To start the chatbot, run the following command:

```bash
python asyst_chatbot.py
```

## Configuration

The chatbot's behavior can be customized by editing the `config.py` file. Here you can change:

- Qdrant connection details (`QDRANT_URL`, `COLLECTION_NAME`)
- Embedding model (`EMBEDDING_MODEL`)
- Large Language Model (`LLM_MODEL`)
- Bot identity (`BOT_NAME`, `BOT_DESCRIPTION`)
