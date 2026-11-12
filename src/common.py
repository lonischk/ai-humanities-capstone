from pathlib import Path
import ollama

ROOT = Path(__file__).resolve().parents[1]
MODELS = ["llama3.2:3b", "qwen2.5:3b"]
EMBED_MODEL = "nomic-embed-text"


def ask(question, model, system=None, context=None):
    """Fragt ein lokales Modell. Optional mit Systemprompt und Quellen."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    user = question
    if context:
        user = f"Quellen:\n{context}\n\nFrage:\n{question}"
    messages.append({"role": "user", "content": user})
    response = ollama.chat(model=model, messages=messages)
    return response["message"]["content"]
