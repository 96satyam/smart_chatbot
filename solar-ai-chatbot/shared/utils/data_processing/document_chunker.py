import json
from pathlib import Path
import re

def create_chunks(agent_name: str, file_path: Path, content: str):
    """
    Splits content into chunks based on Markdown headings (##)
    and attaches rich metadata.
    """
    chunks = []
    # Split by level 2 headings (##), keeping the heading with the content
    # Lookahead assertion `(?=## )` splits the string without consuming the delimiter
    content_parts = re.split(r'(?=## )', content)
    
    for part in content_parts:
        if not part.strip():
            continue

        # The first line of a part should be the heading
        lines = part.strip().split('\n')
        section_title = lines[0].replace('##', '').strip()
        chunk_content = '\n'.join(lines).strip()
        
        # Create a unique, file-safe ID
        safe_title = re.sub(r'[^a-zA-Z0-9_-]', '', section_title.replace(' ', '_')).lower()
        chunk_id = f"{agent_name}_{file_path.stem}_{safe_title}"

        chunk = {
            "chunk_id": chunk_id,
            "content": chunk_content,
            "metadata": {
                "agent_name": agent_name,
                "agent_id": agent_name, # Add agent_id
                "source_file": file_path.name, # Change key to source_file
                "section_title": section_title
            }
        }
        chunks.append(chunk)

    return chunks

def process_agent_documentation(root_dir: Path):
    """
    Walks through the agent documentation directory, processes each file,
    and returns a list of all structured chunks.
    """
    all_chunks = []
    agent_docs_path = root_dir / "data" / "agent_documentation"
    
    if not agent_docs_path.exists():
        print(f"Error: Documentation directory not found at {agent_docs_path}")
        return []

    print(f"Starting chunking process in directory: {agent_docs_path}\n")
    
    for agent_dir in agent_docs_path.iterdir():
        if agent_dir.is_dir():
            agent_name = agent_dir.name
            print(f"Processing agent: {agent_name}")
            for doc_file in agent_dir.glob("*.md"):
                print(f"  -> Processing document: {doc_file.name}")
                with open(doc_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                agent_chunks = create_chunks(agent_name, doc_file, content)
                all_chunks.extend(agent_chunks)
    
    return all_chunks

if __name__ == "__main__":
    PROJECT_ROOT = Path(__file__).parent.parent.parent.parent
    chunks = process_agent_documentation(PROJECT_ROOT)
    
    if chunks:
        print(f"\nChunking complete. Total chunks created: {len(chunks)}")
        
        # Define the output path for the processed data
        output_dir = PROJECT_ROOT / "data" / "processed"
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / "chunked_documentation.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(chunks, f, indent=4)
            
        print(f"\nSuccessfully saved processed chunks to: {output_file}")
