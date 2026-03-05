from dotenv import load_dotenv
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()  # Load environment variables from .env file

pdf_path = Path(__file__).parent / "how-to-code-in-nodejs.pdf"
loader = PyPDFLoader(pdf_path)

# Load this file into the Python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

#print(docs[10])
# Spllit the document into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=400)

chunks = text_splitter.split_documents(documents=docs)

# Create Vector Embeddings from the document chunks
# store the vector embeddings in a vector database like Qdrant

embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

# Create a vector store from the document chunks and the embedding model
# Note: Make sure you have Qdrant running locally on 
# http://localhost:6333/dashboard#/collections
# You can run Qdrant using Docker with the following command:
# docker run -p 6333:6333 qdrant/qdrant
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("Indexing of documents done...")