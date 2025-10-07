from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain.chains import RetrievalQA

load_dotenv()

# --- DATA LOADING AND PROCESSING ---
loader = PyPDFLoader("./data/Imaad-Fakier-CV-180525-(oes).pdf")
documents = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(documents)
print("--- Chunks created ---")

# --- VECTOR STORE CREATION ---
embeddings = OpenAIEmbeddings()
vector_store = Chroma.from_documents(chunks, embeddings)
print("--- Vector store created ---")

# --- RAG CHAIN ---
llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
qa_chain = RetrievalQA.from_chain_type(llm, retriever=vector_store.as_retriever())
print("--- QA Chain ready ---")


# --- ASK QUESTIONS ---
def ask(question):
    print(f"\n> Asking: {question}")
    result = qa_chain.invoke({"query": question})
    print(f"\n< Answer: {result['result']}")


if __name__ == "__main__":
    ask("Summarize Imaad's experience with Python.")
    ask("What is his most impressive full-stack project?")
    ask("Does he have experience with MLOps?")
