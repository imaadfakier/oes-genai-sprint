import chromadb
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

# 1. Load the document
loader = PyPDFLoader("./data/Imaad-Fakier-CV-180525-(oes).pdf")
documents = loader.load()
print(f"--- Loaded {len(documents)} page(s) from your CV ---")

# 2. Split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(documents)
print(f"--- Split CV into {len(chunks)} chunks ---")

# 3. Setup the embedding function
embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))

# 4. Setup ChromaDB client and store the chunks
client = chromadb.Client()
# For persistence: client = chromadb.PersistentClient(path="/path/to/db")
collection = client.get_or_create_collection("cv_collection")

for i, chunk in enumerate(chunks):
    embedding = embeddings.embed_query(chunk.page_content)
    collection.add(ids=[str(i)], embeddings=[embedding], documents=[chunk.page_content])
print("--- Stored chunks in ChromaDB ---")

# 5. Test with a query
query = "What is Imaad's experience with Docker?"
query_embedding = embeddings.embed_query(query)

results = collection.query(query_embeddings=[query_embedding], n_results=2)

print(f"\n--- Querying for: '{query}' ---")
print("--- Most similar chunks from your CV: ---")
for doc in results["documents"][0]:
    print(doc)
    print("-" * 20)
