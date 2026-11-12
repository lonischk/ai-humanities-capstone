import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ask, MODELS

question = ("Eine Scherbe ist rotbraun, hart gebrannt, hat feine Sandmagerung "
            "und eine glatte Oberfläche. Um welche Keramik könnte es sich handeln?")

for model in MODELS:
    print(f"\n--- {model} ---")
    print(ask(question, model))