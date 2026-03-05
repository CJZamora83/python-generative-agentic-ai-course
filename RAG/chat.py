from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

# RAG (Retrieval-Augmented Generation) is a technique that combines retrieval of relevant information from a
# knowledge base with generation of natural language responses.
# In this code snippet, we are implementing a simple RAG system that retrieves relevant
# document chunks from a PDF file based on a user query and generates a response using the retrieved context.

load_dotenv()  # Load environment variables from .env file

openai_client = OpenAI()

# Vector embeddings
embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

# Take user input
user_query = input("Enter your query: ")

# Perform similarity search in the vector database for relevant document chunks
search_results = vector_db.similarity_search(query=user_query, k=3)

context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}"
for result in search_results])

SYSTEM_PROMPT = f"""
You are a helpful AI assistant who answers user query based on the available
context retrieved from a PDF file along with page_contents and page number.

You should only answer the user based on the following context and navigate the
user to open the right page number to know more.

Context:
{context}
"""

resp = openai_client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]
)

print("Answer: ", resp.choices[0].message.content)