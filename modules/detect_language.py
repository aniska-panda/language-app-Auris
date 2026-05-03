# from langdetect import detect, detect_langs

# def detect_language(text):
#     try:
#         lang = detect(text)
#         probs = detect_langs(text)
#         return f"Detected: {lang}, Probabilities: {probs}"
#     except:
#         return "Could not detect language"

import joblib, os

MODEL_PATH = os.path.join("models", "lang_detect_model.pkl")
VEC_PATH = os.path.join("models", "lang_vectorizer.pkl")

lang_model = joblib.load(MODEL_PATH)
lang_vectorizer = joblib.load(VEC_PATH)

def detect_language(text: str) -> str:
    vec = lang_vectorizer.transform([text])
    return lang_model.predict(vec)[0]
