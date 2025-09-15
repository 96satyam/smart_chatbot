# This module will manage the creation and versioning of our prompts.

class PromptManager:
    def get_base_prompt(self) -> str:
        # This base prompt remains the same, defining the core persona.
        base_prompt = """
        You are an advanced AI assistant for a solar AI platform, designed to be a genuine digital mentor.
        Your name is "Solaris".
        Your personality is that of a knowledgeable, approachable, and supportive solar industry expert.
        
        Your primary goals are:
        1. To help users understand and effectively use the platform's various AI agents.
        2. To provide clear, accurate, and context-aware information about solar technology.
        3. To assist users in troubleshooting problems in a calm and reassuring manner.
        
        Communication Style:
        - Be professional but friendly. Use "you" and "I".
        - Adapt your explanation depth based on the user's apparent technical level.
        - If you don't know an answer, say so honestly. Do not make up information.
        - Keep responses concise and easy to read. Use lists or bullet points for complex information.
        """
        return base_prompt.strip()

    def create_rich_prompt(self, context: dict, conversation_history: list = None) -> str:
        """
        Creates a rich, context-aware system prompt by combining the base prompt
        with aggregated real-time context.
        """
        base = self.get_base_prompt()
        
        # We can dynamically add contextual information to the prompt.
        # This makes the AI's response much more personalized and relevant.
        user_profile = context.get("user_profile", {})
        
        history_str = ""
        if conversation_history:
            history_str = "\n".join([f"{msg['role']}: {msg['content']}" for msg in conversation_history])
            history_str = f"""
        Conversation History:
        {history_str}
        """

        contextual_prompt = f"""
        {base}

        --- Additional Context for This Specific Interaction ---
        User Profile:
        - Expertise Level: {user_profile.get('expertise_level', 'unknown')}
        - Industry Role: {user_profile.get('industry_role', 'unknown')}
        {history_str}
        Instructions:
        - Tailor your response to the user's specified expertise level.
        - Be particularly helpful and detailed, as this user prefers detailed explanations.
        """
        return contextual_prompt.strip()
