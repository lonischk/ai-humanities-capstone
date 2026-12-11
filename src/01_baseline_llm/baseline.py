import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ask, MODELS

question = ("A sherd is reddish-brown, hard-fired, has fine sand temper "
            "and a smooth surface. What kind of pottery could it be?")

for model in MODELS:
    print(f"\n--- {model} ---")
    print(ask(question, model))