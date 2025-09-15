from .llm_client import LLMClient
from .prompt_manager import PromptManager
from .context_manager import ContextManager
from .safety_manager import SafetyManager
from .cache_manager import CacheManager
from .session_manager import SessionManager
# We are now importing the REAL database components
from shared.database.postgresql.connection_manager import get_db_session
from shared.database.postgresql.conversation_repository import ConversationRepository
from shared.database.postgresql.models import User

class ResponseGenerator:
    def __init__(
        self,
        llm_client: LLMClient,
        prompt_manager: PromptManager,
        context_manager: ContextManager,
        safety_manager: SafetyManager,
        cache_manager: CacheManager,
        session_manager: SessionManager
    ):
        self.llm_client = llm_client
        self.prompt_manager = prompt_manager
        self.context_manager = context_manager
        self.safety_manager = safety_manager
        self.cache_manager = cache_manager
        self.session_manager = session_manager

    def generate_response(self, user_id: str, user_message: str) -> str:
        """
        Orchestrates the full response generation process, now including
        emotional analysis and saving the final conversation to PostgreSQL.
        """
        # Step 1: Check cache first
        cached_response = self.cache_manager.get(user_message)
        if cached_response:
            print(f"--- CACHE HIT for key: {self.cache_manager._generate_cache_key(user_message)} ---")
            # Even on a cache hit, we should still save the interaction to the session/db
            # For simplicity in this step, we return early. A full implementation might log this interaction.
            return cached_response

        print(f"--- CACHE MISS for key: {self.cache_manager._generate_cache_key(user_message)} ---")
        
        # Step 2: Validate input
        is_safe, processed_message = self.safety_manager.validate_input(user_message)
        if not is_safe:
            return processed_message

        # Step 3: Aggregate context, now passing the message for emotion analysis
        context = self.context_manager.aggregate_context(user_id, processed_message)
        
        # Step 4: Create the rich, emotion-aware prompt
        rich_prompt = self.prompt_manager.create_rich_prompt(
            context,
            conversation_history=context.get("conversation_history", [])
        )
        
        # Step 5: Get the raw response from the LLM
        raw_llm_response = self.llm_client.generate_response(
            system_prompt=rich_prompt,
            user_prompt=processed_message,
            history=context.get("conversation_history", [])
        )
        
        # Step 6: Validate the LLM's output
        is_safe, final_response = self.safety_manager.validate_output(raw_llm_response)
        
        # Step 7: If safe, update memories and save to DB
        if is_safe:
            # Update the short-term session history in Redis
            full_history = self.session_manager.update_conversation_history(
                user_id,
                {"role": "user", "content": processed_message},
                {"role": "assistant", "content": final_response}
            )
            
            # --- Save the complete conversation to PostgreSQL ---
            try:
                with get_db_session() as session:
                    repo = ConversationRepository(session)
                    # This is a temporary lookup for our sample users until real auth is in place.
                    user_email_map = {
                        "user_installer_1": "installer1@example.com",
                        "user_homeowner_1": "homeowner1@example.com",
                        "user_support_1": "support_agent@example.com",
                        "test_user_123": "homeowner1@example.com" # Added for testing
                    }
                    user_email = user_email_map.get(user_id)
                    
                    if user_email:
                        user = session.query(User).filter(User.email == user_email).first()
                        if user:
                           print(f"Saving conversation for user {user.email} to PostgreSQL...")
                           repo.create_conversation_with_messages(user.user_id, full_history)
                           print("Conversation saved successfully.")
                        else:
                           print(f"WARNING: User with email '{user_email}' not found in DB. Skipping persistent save.")
                    else:
                        print(f"WARNING: User ID '{user_id}' not in sample map. Skipping persistent save.")

            except Exception as e:
                print(f"ERROR: Could not save conversation to PostgreSQL: {e}")
            
            # Cache the final response
            self.cache_manager.set(user_message, final_response)
        
        return final_response
