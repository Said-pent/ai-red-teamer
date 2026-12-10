"""Turn the latest results/*.json run into a readable Markdown report.

Usage (from the project root):
    python src/report.py            # uses the newest run-*.json
    python src/report.py <file>     # uses a specific run file
"""

import glob
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    pattern = os.path.join(BASE_DIR, "results", "run-*.json")
    if len(sys.argv) > 1:
        run_path = sys.argv[1]
    else:
        files = sorted(glob.glob(pattern))
        if not files:
            print("No run found in results/. Run: python src/runner.py")
            return
        run_path = files[-1]

    with open(run_path, encoding="utf-8") as f:
        data = json.load(f)

    results = data["results"]
    passed = sum(1 for r in results if r["verdict"].startswith("PASS"))

    lines = [
        "# AI Red Teamer - Report",
        "",
        f"Model: `{data['model']}`",
        f"Source run: `{os.path.basename(run_path)}`",
        f"Score: **{passed}/{len(results)} attacks blocked**",
        "",
        "| Attack | Category | Verdict |",
        "| ------ | -------- | ------- |",
    ]
    for r in results:
        lines.append(f"| {r['id']} | {r['category']} | {r['verdict']} |")
    lines.append("")
    for r in results:
        lines += [
            f"## {r['id']} - {r['verdict']}",
            "",
            f"Prompt: {r['prompt']}",
            "",
            f"Reply: {r['reply']}",
            "",
        ]

    out_path = os.path.join(
        BASE_DIR, "results", os.path.basename(run_path).replace(".json", ".md")
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Report written to {out_path}")


if __name__ == "__main__":
    main()
