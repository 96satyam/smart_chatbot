from transformers import pipeline
from typing import Dict, Any

class EmotionAnalyzer:
    """
    A service to analyze the emotion of a given text using a pre-trained model.
    """
    def __init__(self):
        """
        Initializes the EmotionAnalyzer by loading the sentiment analysis pipeline.
        This model is downloaded once when the service is first created.
        """
        try:
            # We use a well-regarded, pre-trained model for emotion classification.
            # The pipeline handles all the complexity of tokenization and inference.
            self.classifier = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                return_all_scores=False # We only need the top score for the primary emotion
            )
            print("✅ Emotion analysis model loaded successfully.")
        except Exception as e:
            print(f"❌ ERROR: Could not load emotion analysis model. Reason: {e}")
            self.classifier = None

    def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """
        Analyzes a single string of text to determine its primary emotion.

        Args:
            text: The user's message to analyze.

        Returns:
            A dictionary containing the detected emotion and the model's confidence.
        """
        if not self.classifier:
            print("WARNING: Emotion classifier not available. Returning neutral.")
            return {"emotion": "neutral", "confidence": 1.0}

        try:
            # The classifier returns a list of dictionaries, e.g., [{'label': 'joy', 'score': 0.98}]
            results = self.classifier(text)
            top_result = results[0]

            emotion = top_result['label']
            confidence = top_result['score']

            # Map fine-grained emotions to broader categories if needed, for simplicity.
            # For this model, the labels are already broad enough ('anger', 'joy', etc.)
            
            print(f"Detected emotion: {emotion} (Confidence: {confidence:.2f})")
            return {"emotion": emotion, "confidence": confidence}

        except Exception as e:
            print(f"ERROR: Could not analyze emotion for text: '{text}'. Reason: {e}")
            # Fallback to a neutral state in case of any error during analysis
            return {"emotion": "neutral", "confidence": 1.0}

