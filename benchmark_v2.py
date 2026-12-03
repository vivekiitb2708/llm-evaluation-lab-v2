"""Offline evaluation of supplied model responses; no execution of model code."""
import argparse
import json
from pathlib import Path
from collections import defaultdict

def cases():
    result = []
    for i in range(1, 21):
        for category, prompt, answer in [
            ("math", f"What is {i} squared? Return only the integer.", str(i*i)),
            ("science", f"Starting with {8*i} grams, how many grams remain after three half-lives? Return only the number.", str(i)),
            ("logic", f"All A are B. There are {i} A. Must at least {i} B exist? Answer yes or no.", "yes"),
            ("instruction", f"Return exactly the uppercase string item{i}.", f"ITEM{i}"),
            ("coding", f"What does len(list(range({i}))) return? Return only the integer.", str(i)),
        ]:
            result.append({"id": f"{category}-{i}", "category": category, "prompt": prompt, "expected": answer})
    return result

def evaluate(dataset, responses):
    if not isinstance(responses, dict):
        raise ValueError("Responses must be an object mapping IDs to strings")
    ids = [c["id"] for c in dataset]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate case IDs")
    if set(responses) - set(ids):
        raise ValueError("Unknown response IDs")
    groups = defaultdict(lambda: {"total": 0, "passed": 0})
    rows = []
    for c in dataset:
        answer = responses.get(c["id"])
        if answer is not None and not isinstance(answer, str):
            raise ValueError("Responses must be strings")
        passed = answer == c["expected"]
        reason = "pass" if passed else "missing" if answer is None else "mismatch"
        groups[c["category"]]["total"] += 1
        groups[c["category"]]["passed"] += int(passed)
        rows.append({"id": c["id"], "category": c["category"], "passed": passed, "reason": reason})
    return {"total": len(rows), "passed": sum(r["passed"] for r in rows), "categories": dict(groups), "cases": rows}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--responses", help="JSON object mapping case IDs to collected responses")
    p.add_argument("--output", default="benchmark_report.json")
    p.add_argument("--export-prompts", action="store_true")
    a = p.parse_args()
    dataset = cases()
    if a.export_prompts:
        report = [{k:v for k,v in c.items() if k != "expected"} for c in dataset]
    elif a.responses:
        report = evaluate(dataset, json.loads(Path(a.responses).read_text(encoding="utf-8")))
    else:
        mock = {c["id"]: c["expected"] if i % 5 else "wrong" for i,c in enumerate(dataset)}
        report = {"source": "synthetic fixture, not model performance", **evaluate(dataset, mock)}
    Path(a.output).write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("Wrote", a.output)

if __name__ == "__main__":
    main()
