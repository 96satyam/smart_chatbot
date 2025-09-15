import json
from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI
import pinecone
import numpy as np

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = "solar-knowledge-base"
ROOT_DIR = Path.cwd()
CHUNK_FILE_PATH = ROOT_DIR / "solar-ai-chatbot" / "data" / "processed" / "chunked_documentation.json"

# Initialize clients
client = OpenAI(api_key=OPENAI_API_KEY)
pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)

def calculate_cosine_similarity(vec1, vec2):
    """Calculates the cosine similarity between two vectors."""
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

def validate_documentation_chunks(file_path: Path):
    """
    Performs structural quality checks on the chunked documentation JSON file.
    """
    print("\n--- Running Content Quality Checks ---")
    if not file_path.exists():
        print(f"Error: Chunk file not found at {file_path}")
        return False

    with open(file_path, 'r') as f:
        chunks = json.load(f)

    errors_found = 0
    for i, chunk in enumerate(chunks):
        # Check for presence of key fields
        if "chunk_id" not in chunk or not chunk["chunk_id"]:
            print(f"Error in chunk {i}: Missing or empty 'chunk_id'.")
            errors_found += 1
        if "content" not in chunk or not chunk["content"]:
            print(f"Error in chunk {i}: Missing or empty 'content'.")
            errors_found += 1
        
        # Check content length
        content_len = len(chunk.get("content", ""))
        if not (50 < content_len < 5000): # Loosened constraints for real data
            print(f"Warning in chunk {i} ('{chunk.get('chunk_id')}'): Content length ({content_len}) is outside the ideal range of 50-5000 characters.")

        # Check metadata
        if "metadata" not in chunk or not isinstance(chunk["metadata"], dict):
            print(f"Error in chunk {i}: Missing or invalid 'metadata'.")
            errors_found += 1
        else:
            if "agent_name" not in chunk["metadata"] or not chunk["metadata"]["agent_name"]:
                print(f"Error in chunk {i}: Metadata is missing 'agent_name'.")
                errors_found += 1
            if "section_title" not in chunk["metadata"] or not chunk["metadata"]["section_title"]:
                print(f"Error in chunk {i}: Metadata is missing 'section_title'.")
                errors_found += 1

    if errors_found == 0:
        print(f"Success! Validated {len(chunks)} chunks. All structural checks passed.")
        return True
    else:
        print(f"Validation Failed. Found {errors_found} critical errors in {len(chunks)} chunks.")
        return False

def validate_embedding_quality():
    """
    Performs a semantic sanity check on the embeddings.
    """
    print("\n--- Running Embedding Quality Validation ---")
    
    similar_concepts = [
        ("how to install a solar panel", "what is the setup process for a photovoltaic system"),
        ("troubleshooting low efficiency", "diagnosing poor performance optimization"),
        ("what is the purpose of the llm gateway", "explain the function of the llm gateway agent")
    ]
    
    all_passed = True
    for concept1, concept2 in similar_concepts:
        try:
            # Generate embeddings for both concepts
            vec1 = client.embeddings.create(input=[concept1], model="text-embedding-ada-002").data[0].embedding
            vec2 = client.embeddings.create(input=[concept2], model="text-embedding-ada-002").data[0].embedding
            
            # Calculate similarity
            similarity = calculate_cosine_similarity(vec1, vec2)
            
            print(f"Similarity between '{concept1}' and '{concept2}': {similarity:.4f}")
            
            if similarity < 0.8: # Using a high threshold for very similar concepts
                print(f"  -> WARNING: Similarity is lower than expected for related concepts.")
                all_passed = False
            else:
                print(f"  -> PASSED: High similarity confirmed.")

        except Exception as e:
            print(f"An error occurred while validating embeddings: {e}")
            all_passed = False
            break
            
    if all_passed:
        print("Success! All semantic similarity checks passed.")
        return True
    else:
        print("Validation Warning: Some semantic similarity checks did not meet the threshold.")
        return False

if __name__ == "__main__":
    print("Starting Data Quality and Validation Process...")
    
    # Run content validation
    content_valid = validate_documentation_chunks(CHUNK_FILE_PATH)
    
    # Run embedding validation
    embedding_valid = validate_embedding_quality()
    
    print("\n--- Validation Summary ---")
    if content_valid and embedding_valid:
        print("✅ All data validation checks passed successfully!")
    else:
        print("❌ Some data validation checks failed or raised warnings. Please review the output above.")
