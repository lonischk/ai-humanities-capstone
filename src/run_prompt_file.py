import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import ask, with_footer, MODELS, ROOT

QUESTIONS = [
    "A sherd is reddish-brown, hard-fired, has fine sand temper and a smooth surface. What kind of pottery could it be?",
    "A sherd is grey, fired in a reducing atmosphere, wheel-thrown, with a burnished surface and rouletted decoration. What kind of pottery could it be?",
    "A rim sherd is coarse, handmade, tempered with crushed shell, soft, and has a sooty black exterior. What kind of pottery could it be?",
]

if len(sys.argv) < 2:
    print("Usage: python src/run_prompt_file.py <path to prompt file>")
    sys.exit(1)

prompt_path = Path(sys.argv[1])
system = prompt_path.read_text(encoding="utf-8")

out = [f"# Outputs for {prompt_path.name} ({date.today()}, temperature 0)\n"]
for qi, q in enumerate(QUESTIONS, 1):
    for model in MODELS:
        print(f"Q{qi} | {model} ...", flush=True)
        answer = with_footer(ask(q, model, system=system, temperature=0))
        out.append(f"## Q{qi} | {model}\n\n**Question:**\n> {q}\n\n**Output:**\n{answer}\n")

target = ROOT / "docs" / f"outputs_{prompt_path.stem}.md"
target.parent.mkdir(exist_ok=True)
target.write_text("\n".join(out), encoding="utf-8")
print("Saved:", target)