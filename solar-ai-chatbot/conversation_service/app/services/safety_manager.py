# This service is now upgraded to be more robust.

from profanity_check import predict

# We define our own list of words that are inappropriate for our professional context.
# A `set` is used for very fast lookups.
CUSTOM_BLOCKLIST = {
    "hell", "damn", "crap", "bitch", "asshole" 
    # Add any other words you deem inappropriate for your platform
}

class SafetyManager:
    def _contains_blocked_words(self, text: str) -> bool:
        """Checks if the text contains any words from our custom blocklist."""
        # We check a lowercased version of the text to catch all variations.
        lower_text = text.lower()
        for word in CUSTOM_BLOCKLIST:
            if word in lower_text:
                return True
        return False

    def validate_input(self, input_text: str) -> tuple[bool, str]:
        """
        Performs safety checks on the user's incoming message.
        """
        # 1. Check our custom blocklist first.
        if self._contains_blocked_words(input_text):
            print(f"Safety Violation Detected in INPUT: Custom blocked word found.")
            safe_response = "I'm sorry, I cannot process a request with that language. Please rephrase your question."
            return (False, safe_response)
            
        # 2. Use the library for more general checks.
        if predict([input_text])[0]:
            print(f"Safety Violation Detected in INPUT: Profanity-check library flagged content.")
            safe_response = "I'm sorry, I cannot process a request with that language. Please rephrase your question."
            return (False, safe_response)
            
        return (True, input_text)

    def validate_output(self, output_text: str) -> tuple[bool, str]:
        """
        Performs safety checks on the AI's generated response.
        This is a failsafe in case the AI hallucinates inappropriate content.
        """
        if self._contains_blocked_words(output_text) or predict([output_text])[0]:
            print(f"Safety Violation Detected in OUTPUT: Inappropriate content found in LLM response.")
            safe_response = "I'm sorry, I've generated a response that doesn't meet our safety standards. Please try again."
            return (False, safe_response)

        return (True, output_text)