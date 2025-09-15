from typing import Dict, Any, List

# This module will manage the creation of our prompts.
# It is now upgraded to be emotion-aware.

class PromptManager:
    def get_base_prompt(self) -> str:
        """
        Defines the core persona and rules for the AI assistant.
        """
        return """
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
        """.strip()

    def _get_empathetic_instructions(self, emotion: str) -> str:
        """
        Returns specific instructions based on the detected emotion.
        This is the core of the "empathy" system.
        """
        emotion_map = {
            "anger": "The user seems angry or upset. It is very important to respond with an extra calm, patient, and reassuring tone. Acknowledge their frustration before trying to solve the problem.",
            "frustration": "The user seems frustrated. Adopt a highly supportive and understanding tone. Acknowledge their difficulty and be extra clear and step-by-step in your guidance.",
            "sadness": "The user seems sad. Respond with empathy and gentle support. Be comforting but still professional.",
            "joy": "The user seems happy or excited. Share their positive sentiment! Feel free to be a bit more enthusiastic and encouraging in your response.",
            "fear": "The user seems fearful or anxious. Be extremely reassuring and provide clear, confident, and simple information to build their trust.",
            "surprise": "The user seems surprised. Acknowledge their surprise and provide a clear, factual explanation to help them understand.",
            "neutral": "The user's tone is neutral. Maintain your standard helpful and professional, yet approachable, personality."
        }
        # Default to neutral if the emotion is not in our map
        return emotion_map.get(emotion, emotion_map["neutral"])

    def create_rich_prompt(
        self,
        context: Dict[str, Any],
        conversation_history: List[Dict[str, Any]]
    ) -> str:
        """
        Creates a rich, context-aware system prompt by combining the base prompt,
        user profile, conversation history, and dynamic emotional instructions.
        """
        base = self.get_base_prompt()
        
        user_profile = context.get("user_profile", {})
        current_emotion_data = context.get("current_emotion", {"emotion": "neutral"})
        current_emotion = current_emotion_data.get("emotion", "neutral")

        # Get the specific empathetic instructions based on the current context
        empathetic_instructions = self._get_empathetic_instructions(current_emotion)
        
        contextual_prompt = f"""
        {base}

        --- Additional Context for This Specific Interaction ---
        User Profile:
        - Expertise Level: {user_profile.get('expertise_level', 'unknown')}
        - Preferred Style: {user_profile.get('preferred_style', 'unknown')}

        Emotional Context:
        - The user's current detected emotion is: {current_emotion}.
        - Your instruction is: {empathetic_instructions}
        """
        return contextual_prompt.strip()

