import joblib

class CodeLanguageService:
    def __init__(self, model_path):
        # Load full pipeline (TF-IDF + classifier)
        self.model = joblib.load(model_path)

    def detect(self, user_code):
        # Predict language
        prediction = self.model.predict([user_code])[0]

        # Get probabilities if supported (SVC needs probability=True)
        confidence = None

        if hasattr(self.model, "predict_proba"):
            probs = self.model.predict_proba([user_code])[0]
            confidence = max(probs)

        return {
            "label": prediction,
            "confidence": float(confidence) if confidence else None
        }