import subprocess
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
# Set the project root to ensure all paths are correct, regardless of where the script is run from
PROJECT_ROOT = Path(__file__).parent.parent.parent
# It's important to set the working directory for subprocess calls
os.chdir(PROJECT_ROOT)

PG_USER = "solar_bot_user"
PG_DB = "solar_chatbot"
PG_HOST = "localhost"

# Define the paths to our utility scripts.
# We assume they have been refactored to be callable functions.
# For this example, we will call them via subprocess as we have been doing.
CHUNK_SCRIPT = "solar-ai-chatbot/shared/utils/data_processing/document_chunker.py"
EMBEDDING_SCRIPT = "solar-ai-chatbot/shared/utils/data_processing/embedding_generator.py"
GRAPH_SCRIPT = "solar-ai-chatbot/shared/utils/data_processing/graph_builder.py"
SEED_SCRIPT = "solar-ai-chatbot/shared/utils/data_processing/sample_data_loader.py"
VALIDATOR_SCRIPT = "solar-ai-chatbot/shared/utils/validation/data_validator.py"

def run_command(command, **kwargs):
    """Helper function to run a command and check for errors."""
    print(f"\n--- Running: {' '.join(command)} ---")
    result = subprocess.run(command, capture_output=True, text=True, **kwargs)
    if result.returncode != 0:
        print("--- ERROR ---")
        print(result.stdout)
        print(result.stderr)
        raise Exception(f"Command failed: {' '.join(command)}")
    print("--- SUCCESS ---")
    print(result.stdout)
    return True

def run_sql_migrations():
    """Runs all SQL migration files in order."""
    print("\n--- Running PostgreSQL Migrations ---")
    migration_dir = PROJECT_ROOT / "solar-ai-chatbot" / "shared" / "database" / "postgresql" / "migrations"
    
    pg_password = os.getenv("PG_DB_PASSWORD")
    if not pg_password:
        raise Exception("PG_DB_PASSWORD not found in .env file. Please set it to run migrations.")

    # Create a copy of the current environment variables and add PGPASSWORD
    env_with_password = os.environ.copy()
    env_with_password["PGPASSWORD"] = pg_password
    
    # Ensure migrations run in the correct order by sorting them alphabetically
    migration_files = sorted(migration_dir.glob("*.sql"))
    
    for file in migration_files:
        command = [
            "psql",
            "-U", PG_USER,
            "-d", PG_DB,
            "-h", PG_HOST,
            "-f", str(file)
        ]
        # Note: This will prompt for a password for each file. 
        # For true automation, a .pgpass file should be configured.
        run_command(command, env=env_with_password)
    print("--- All SQL migrations completed. ---")

def run_python_scripts():
    """Runs all the Python data processing scripts."""
    scripts_to_run = [
        CHUNK_SCRIPT,
        EMBEDDING_SCRIPT,
        GRAPH_SCRIPT,
        SEED_SCRIPT,
        VALIDATOR_SCRIPT
    ]
    for script in scripts_to_run:
        run_command(["python3", script])

def main():
    """Main orchestrator function for the entire data migration and seeding process."""
    print("🚀 Starting Full Data Migration and Seeding Process 🚀")
    
    try:
        # Step 1: Run all database schema and indexing migrations
        run_sql_migrations()
        
        # Step 2: Run all data processing and validation scripts
        run_python_scripts()
        
        print("\n✅✅✅ Full Data Migration and Seeding Process Completed Successfully! ✅✅✅")
        
    except Exception as e:
        print(f"\n❌❌❌ An error occurred during the migration process: {e} ❌❌❌")

if __name__ == "__main__":
    main()
