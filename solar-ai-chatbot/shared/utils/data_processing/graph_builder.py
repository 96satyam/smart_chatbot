import os
import json
from pathlib import Path
from neo4j import GraphDatabase
from dotenv import load_dotenv

# --- CONFIGURATION ---
load_dotenv()
NEO4J_URI = os.environ.get("NEO4J_URI")
NEO4J_USER = os.environ.get("NEO4J_USER")
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD")

if not all([NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD]):
    raise ValueError("Please set your NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD in a .env file.")

class KnowledgeGraphBuilder:
    """
    Connects to Neo4j and builds the knowledge graph from processed chunk data.
    """
    def __init__(self, uri, user, password):
        self._driver = GraphDatabase.driver(uri, auth=(user, password))
        print("Successfully connected to Neo4j Aura.")

    def close(self):
        self._driver.close()

    def build_graph(self, chunks: list):
        """
        Builds the graph by creating Agent and Topic nodes and their relationships.
        Uses MERGE to avoid creating duplicate nodes.
        """
        with self._driver.session() as session:
            # Clear the database for a fresh start
            print("Clearing existing graph data...")
            session.run("MATCH (n) DETACH DELETE n")
            print("Graph cleared.")
            
            total_chunks = len(chunks)
            print(f"Starting to build graph from {total_chunks} chunks...")

            for i, chunk in enumerate(chunks):
                metadata = chunk.get("metadata", {})
                agent_id = metadata.get("agent_id")
                section_title = metadata.get("section_title")

                if agent_id and section_title:
                    # Use MERGE to create the Agent node if it doesn't exist
                    session.run(
                        "MERGE (a:Agent {agent_id: $agent_id}) SET a.name = $agent_name",
                        agent_id=agent_id,
                        agent_name=agent_id.replace('_', ' ').title() # A prettier name
                    )
                    
                    # Use MERGE to create the Topic node if it doesn't exist
                    session.run(
                        "MERGE (t:Topic {name: $topic_name})",
                        topic_name=section_title
                    )
                    
                    # Use MERGE to create the relationship if it doesn't exist
                    session.run(
                        """
                        MATCH (a:Agent {agent_id: $agent_id})
                        MATCH (t:Topic {name: $topic_name})
                        MERGE (a)-[r:HANDLES]->(t)
                        """,
                        agent_id=agent_id,
                        topic_name=section_title
                    )
                
                if (i + 1) % 50 == 0:
                    print(f"  -> Processed {i + 1}/{total_chunks} chunks...")
            
            print("Graph build process complete!")

if __name__ == '__main__':
    chunk_file_path = Path("solar-ai-chatbot/data/processed/chunked_documentation.json")
    if not chunk_file_path.exists():
        raise FileNotFoundError(f"Chunk file not found at {chunk_file_path}.")

    with open(chunk_file_path, 'r', encoding='utf-8') as f:
        chunk_data = json.load(f)

    builder = KnowledgeGraphBuilder(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)
    builder.build_graph(chunk_data)
    builder.close()
    print("Neo4j connection closed.")
