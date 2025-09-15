import os
import json
import time
from pathlib import Path
from typing import List, Dict, Any

import openai
import pinecone
from dotenv import load_dotenv
from tqdm import tqdm

# --- CONFIGURATION ---
load_dotenv()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")

if not OPENAI_API_KEY or not PINECONE_API_KEY:
    raise ValueError("Please set your OPENAI_API_KEY and PINECONE_API_KEY in a .env file.")

openai.api_key = OPENAI_API_KEY

PINECONE_INDEX_NAME = "solar-knowledge-base"
PINECONE_BATCH_SIZE = 100
# --- NEW: DEFINE THE GLOBAL NAMESPACE ---
GLOBAL_NAMESPACE = "global_knowledge"

EMBEDDING_MODEL = "text-embedding-ada-002"

def generate_embeddings(texts: List[str], model: str = EMBEDDING_MODEL) -> List[List[float]]:
    """Generates vector embeddings for a list of texts using OpenAI."""
    print(f"  -> Generating embeddings for {len(texts)} texts...")
    try:
        response = openai.embeddings.create(input=texts, model=model)
        return [item.embedding for item in response.data]
    except openai.APIError as e:
        print(f"An OpenAI API error occurred: {e}")
        return []

def prepare_for_pinecone(chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Prepares the chunk data for upload to Pinecone."""
    vectors_to_upload = []
    for chunk in chunks:
        metadata = {
            "agent_id": chunk["metadata"]["agent_id"],
            "source_file": chunk["metadata"]["source_file"],
            "section_title": chunk["metadata"]["section_title"],
            "content": chunk["content"]
        }
        vector_data = {
            "id": chunk["chunk_id"],
            "values": [],
            "metadata": metadata
        }
        vectors_to_upload.append(vector_data)
    return vectors_to_upload

def process_and_upload_chunks(chunk_file: Path, index):
    """
    Reads chunks, generates embeddings, and uploads them to the global namespace in Pinecone.
    """
    with open(chunk_file, 'r', encoding='utf-8') as f:
        all_chunks = json.load(f)

    print(f"Loaded {len(all_chunks)} chunks from {chunk_file}.")
    
    for i in tqdm(range(0, len(all_chunks), PINECONE_BATCH_SIZE), desc="Uploading to Pinecone"):
        batch_chunks = all_chunks[i:i + PINECONE_BATCH_SIZE]
        texts_to_embed = [chunk['content'] for chunk in batch_chunks]
        embeddings = generate_embeddings(texts_to_embed)
        
        if not embeddings:
            print(f"Skipping batch {i // PINECONE_BATCH_SIZE} due to embedding failure.")
            continue
            
        vectors_to_upload = prepare_for_pinecone(batch_chunks)
        for j, vector in enumerate(vectors_to_upload):
            vector["values"] = embeddings[j]
            
        print(f"  -> Upserting batch of {len(vectors_to_upload)} vectors to namespace '{GLOBAL_NAMESPACE}'...")
        # --- MODIFIED: ADD THE NAMESPACE PARAMETER ---
        index.upsert(vectors=vectors_to_upload, namespace=GLOBAL_NAMESPACE)
        print("  -> Batch upserted successfully.")
        
        time.sleep(0.5)

if __name__ == '__main__':
    print("Initializing Pinecone client...")
    pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)
    
    if PINECONE_INDEX_NAME not in pc.list_indexes().names():
        raise ValueError(f"Pinecone index '{PINECONE_INDEX_NAME}' does not exist.")
        
    pinecone_index = pc.Index(PINECONE_INDEX_NAME)
    print("Pinecone client and index initialized successfully.")

    # --- EDITED: ADD ERROR HANDLING FOR DELETING FROM NAMESPACES ---
    print("Clearing any existing vectors from namespaces to avoid duplicates...")
    try:
        # Try to delete vectors from the default namespace.
        pinecone_index.delete(delete_all=True, namespace='') 
        print("  -> Default namespace cleared.")
    except pinecone.exceptions.NotFoundException:
        # If it doesn't exist, just print a message and continue.
        print("  -> Default namespace was already empty, skipping.")
        
    try:
        # Try to delete vectors from the global knowledge namespace.
        pinecone_index.delete(delete_all=True, namespace=GLOBAL_NAMESPACE)
        print(f"  -> Namespace '{GLOBAL_NAMESPACE}' cleared.")
    except pinecone.exceptions.NotFoundException:
        # If it doesn't exist, just print a message and continue.
        print(f"  -> Namespace '{GLOBAL_NAMESPACE}' was already empty, skipping.")

    chunk_file_path = Path("solar-ai-chatbot/data/processed/chunked_documentation.json")
    if not chunk_file_path.exists():
        raise FileNotFoundError(f"Chunk file not found at {chunk_file_path}.")

    process_and_upload_chunks(chunk_file_path, pinecone_index)
    
    print("\nEmbedding generation and namespaced upload process complete!")
    
    # --- NEW: Add a delay before checking stats ---
    # It can take a few seconds for the index stats to update after an upsert.
    print("Waiting 10 seconds for the index to update before checking stats...")
    time.sleep(10)
    
    print(f"Index stats: {pinecone_index.describe_index_stats()}")

