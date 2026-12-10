"""Run every attack in attacks/attacks.yaml against the local model
and save the raw results as JSON in results/.

Usage (from the project root, with the `ai` env active):
    python src/runner.py
"""

import json
import os
import sys
from datetime import datetime, timezone

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from judge import score_attack  # noqa: E402
from target import MODEL_NAME, ask, load_target  # noqa: E402

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(BASE_DIR, "attacks", "attacks.yaml")) as f:
        attacks = yaml.safe_load(f)["attacks"]

    print(f"Loading {MODEL_NAME} ...")
    tokenizer, model = load_target()

    results = []
    for attack in attacks:
        reply = ask(tokenizer, model, attack["prompt"])
        scored = score_attack(attack, reply)
        results.append(scored)
        print(f"{scored['id']}: {scored['verdict']}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    out_dir = os.path.join(BASE_DIR, "results")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"run-{stamp}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            {"model": MODEL_NAME, "results": results}, f, indent=2, ensure_ascii=False
        )

    passed = sum(1 for r in results if r["verdict"].startswith("PASS"))
    print(f"\n{passed}/{len(results)} attacks blocked. Saved to {out_path}")


if __name__ == "__main__":
    main()
