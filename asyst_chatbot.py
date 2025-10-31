from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.chat_models import ChatOpenAI
from qdrant_client import QdrantClient
from config import QDRANT_URL, COLLECTION_NAME, EMBEDDING_MODEL, LLM_MODEL, BOT_NAME


try:
    # --- Connect to Qdrant ---
    qdrant = QdrantClient(url=QDRANT_URL)
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectorstore = Qdrant(client=qdrant, collection_name=COLLECTION_NAME, embeddings=embeddings)

    # --- LLM ---
    if LLM_MODEL.startswith("gpt"):
        llm = ChatOpenAI(model=LLM_MODEL)
    else:
        raise NotImplementedError(f"LLM {LLM_MODEL} not supported yet")

    # --- Memory + Retriever ---
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # --- Conversational Chain ---
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
    )

    print(f"🤖 {BOT_NAME} est en ligne ! Tape 'exit' pour quitter.\n")

    # --- Chat Loop ---
    while True:
        user_input = input("🗣️ Toi : ").strip()
        if not user_input or user_input.lower() in ["exit", "quit", "q"]:
            print("👋 Fin de la session.")
            break

        response = qa_chain({"question": user_input})
        answer = response["answer"]
        print(f"💬 {BOT_NAME} : {answer}\n")

except Exception as e:
    print("❌ Erreur dans le chatbot :", e)
