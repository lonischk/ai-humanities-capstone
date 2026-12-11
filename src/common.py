from pathlib import Path
import ollama

ROOT = Path(__file__).resolve().parents[1]
MODELS = ["llama3.2:3b", "qwen2.5:3b"]
EMBED_MODEL = "nomic-embed-text"

FOOTER = (
    "\n\n---\nNote (fixed text added by the system, not by the model): "
    "This is a suggestion, not an identification. Fabric, size and height, temper, "
    "decoration, find context, excavation features (e.g. stratigraphy, associated finds) "
    "and geographic data are essential for a reliable determination. Dating depends "
    "on the find context and cannot be derived from a description alone. "
    "A specialist must examine the sherd."
)


def ask(question, model, system=None, context=None, temperature=None):
    """Fragt ein lokales Modell. Optional mit Systemprompt, Quellen und Temperatur."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    user = question
    if context:
        user = f"Sources:\n{context}\n\nQuestion:\n{question}"
    messages.append({"role": "user", "content": user})
    kwargs = {}
    if temperature is not None:
        kwargs["options"] = {"temperature": temperature}
    response = ollama.chat(model=model, messages=messages, **kwargs)
    return response["message"]["content"]


def with_footer(answer):
    """Hängt den festen Hinweis an jede Antwort an."""
    return answer + FOOTER