import psycopg2
import json
from pathlib import Path
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Database Connection Details ---
# It's best practice to get these from environment variables
DB_NAME = "solar_chatbot"
DB_USER = "solar_bot_user"
DB_PASSWORD = os.getenv("PG_DB_PASSWORD")
DB_HOST = "localhost"
DB_PORT = "5432"

# --- File Paths ---
# Use pathlib for robust path handling
# Assuming the script is run from the project's root directory
ROOT_DIR = Path.cwd() 
USERS_FILE = ROOT_DIR / "solar-ai-chatbot" / "data" / "initial_seeds" / "users.json"
CONVERSATIONS_FILE = ROOT_DIR / "solar-ai-chatbot" / "data" / "initial_seeds" / "sample_conversations.json"

def load_sample_data():
    """Connects to the DB, clears old sample data, and loads new data."""
    conn = None
    try:
        # --- Connect to the database ---
        print("Connecting to the PostgreSQL database...")
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        print("Connection successful.")
        cursor = conn.cursor()

        # --- Clear existing data to make this script re-runnable ---
        print("Clearing existing sample data...")
        cursor.execute("TRUNCATE TABLE messages, conversations, users RESTART IDENTITY CASCADE;")
        print("Tables cleared.")

        # --- Load Users ---
        print(f"Loading users from {USERS_FILE}...")
        with open(USERS_FILE, 'r') as f:
            users_data = json.load(f)

        for user_data in users_data["users"]:
            cursor.execute(
                """
                INSERT INTO users (email, user_tier, technical_expertise_level, industry_role, preferences)
                VALUES (%s, %s, %s, %s, %s::jsonb);
                """,
                (
                    user_data["email"],
                    user_data["user_tier"],
                    user_data.get("technical_expertise_level"),
                    user_data.get("industry_role"),
                    json.dumps(user_data.get("preferences", {}))
                )
            )
            print(f"  -> Inserted user: {user_data['email']}")

        # --- Load Conversations and Messages ---
        print(f"Loading conversations from {CONVERSATIONS_FILE}...")
        with open(CONVERSATIONS_FILE, 'r') as f:
            conversations_data = json.load(f)

        for conv_data in conversations_data["conversations"]:
            # Fallback for different possible user identifiers in the JSON
            user_email = conv_data.get("user_email")
            if not user_email:
                 print(f"  -> Skipping conversation with missing 'user_email'.")
                 continue

            cursor.execute("SELECT user_id FROM users WHERE email = %s;", (user_email,))
            user_id_result = cursor.fetchone()
            if not user_id_result:
                print(f"  -> Skipping conversation for unknown user: {user_email}")
                continue
            user_id = user_id_result[0]

            # Create the conversation record and get its ID
            # Use .get() to provide a default summary if the key is missing
            conversation_summary = conv_data.get("conversation_summary", "No summary available.")
            cursor.execute(
                """
                INSERT INTO conversations (user_id, conversation_summary)
                VALUES (%s, %s) RETURNING conversation_id;
                """,
                (user_id, conversation_summary)
            )
            conversation_id = cursor.fetchone()[0]
            print(f"  -> Created conversation {conversation_id} for user {user_email}")

            # Insert messages for the conversation
            for msg in conv_data.get("messages", []):
                # Insert user message
                if "user" in msg:
                    cursor.execute(
                        """
                        INSERT INTO messages (conversation_id, sender_type, content)
                        VALUES (%s, 'user', %s);
                        """,
                        (conversation_id, msg["user"])
                    )
                
                # Insert assistant message with the corrected sender_type
                if "assistant" in msg:
                    cursor.execute(
                        """
                        INSERT INTO messages (conversation_id, sender_type, content)
                        VALUES (%s, 'bot', %s);
                        """,
                        (conversation_id, msg["assistant"])
                    )

        # --- Commit all changes ---
        conn.commit()
        print("\nSample data successfully loaded and committed.")

    except FileNotFoundError as e:
        print(f"Error: Could not find a data file. Make sure the paths are correct.")
        print(f"Details: {e}")
        if conn:
            conn.rollback()
    except (Exception, psycopg2.Error) as error:
        print(f"Error while loading sample data: {error}")
        if conn:
            conn.rollback()

    finally:
        # --- Close the connection ---
        if conn:
            cursor.close()
            conn.close()
            print("Database connection closed.")

if __name__ == "__main__":
    load_sample_data()

