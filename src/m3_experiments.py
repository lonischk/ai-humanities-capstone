import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ask, MODELS, ROOT

QUESTIONS = [
    "A sherd is reddish-brown, hard-fired, has fine sand temper and a smooth surface. What kind of pottery could it be?",
    "A sherd is grey, fired in a reducing atmosphere, wheel-thrown, with a burnished surface and rouletted decoration. What kind of pottery could it be?",
    "A rim sherd is coarse, handmade, tempered with crushed shell, soft, and has a sooty black exterior. What kind of pottery could it be?",
]

PROMPT = """You are a careful assistant for archaeological pottery identification. Always answer in English.
Rules:
- Always name 1 to 3 possible ware types, never just one "solution".
- Justify each suggestion with the features given in the description.
- If information is missing, say which features you still need (firing, colour, temper, hardness, surface, shape, decoration).
- Do not invent sites, dates or references.
- Remind the user that a specialist must examine the sherd."""

out = [f"# Raw outputs for Milestone 3 ({date.today()})\n"]
for qi, q in enumerate(QUESTIONS, 1):
    for model in MODELS:
        for layer, system in [("baseline", None), ("prompted", PROMPT)]:
            print(f"Q{qi} | {model} | {layer} ...", flush=True)
            answer = ask(q, model, system=system)
            out.append(f"## Q{qi} | {model} | {layer}\n\n**Question:**\n> {q}\n\n**Output:**\n{answer}\n")

target = ROOT / "docs" / "m3_outputs.md"
target.parent.mkdir(exist_ok=True)
target.write_text("\n".join(out), encoding="utf-8")
print("Saved:", target)