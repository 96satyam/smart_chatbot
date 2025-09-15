import os
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# --- IMPORTANT ---
# 1. Replace "YOUR_API_KEY" with your actual Pinecone API key.
#    (Even better, use environment variables as shown below).
# 2. Find your cloud and region in the Pinecone dashboard and replace
#    'aws' and 'us-west-2' if they are different.

# It's best practice to store your API key in an environment variable
# and not directly in the code.
api_key = os.environ.get("PINECONE_API_KEY")
if not api_key:
    raise ValueError("PINECONE_API_KEY environment variable not set")

# 1. Initialize the Pinecone client
pc = Pinecone(api_key=api_key)

# 2. Define your index name
index_name = "solar-knowledge-base"

# 3. Check if the index already exists and create it if it doesn't
if index_name not in pc.list_indexes().names():
    print(f"Creating index '{index_name}'...")
    pc.create_index(
        name=index_name,
        dimension=1536,         # For OpenAI's text-embedding-ada-002 model
        metric="cosine",        # Cosine is a good choice for text similarity
        spec=ServerlessSpec(
            cloud="aws",        # Or "gcp", "azure"
            region="us-east-1"  # Example: "us-east-1", "eu-west-1", etc.
        )
    )
    print(f"Index '{index_name}' created successfully.")
else:
    print(f"Index '{index_name}' already exists.")