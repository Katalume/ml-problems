#!/usr/bin/env python3
"""Build build/problems.json — the import bundle the backend consumes.

Maps each problem folder onto the backend's import payload:

  {
    "problems": [
      {
        "slug", "title", "description", "difficulty", "tags", "constraints",
        "starterCode", "editorial": {...} | null,
        "sampleTestCases": [{input, output, explanation?}],   # public cases
        "testcases": [{input, expectedOutput, isPublic, timeLimit, memoryLimit}]
      }
    ]
  }

Run tools/validate.py first; export assumes a valid catalog.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import PROBLEMS_DIR, ROOT, parse_meta  # noqa: E402


def build_problem(folder):
    meta = parse_meta(folder / "meta.yaml")
    testcases_raw = json.loads((folder / "testcases.json").read_text(encoding="utf-8"))

    testcases = [
        {
            "input": tc["input"],
            "expectedOutput": tc["expectedOutput"],
            "isPublic": bool(tc.get("isPublic", False)),
            "timeLimit": float(meta["time_limit"]),
            "memoryLimit": int(meta["memory_limit"]),
        }
        for tc in testcases_raw
    ]
    samples = [
        {
            "input": tc["input"],
            "output": tc["expectedOutput"],
            **({"explanation": tc["explanation"]} if tc.get("explanation") else {}),
        }
        for tc in testcases_raw
        if tc.get("isPublic")
    ]

    editorial_keys = ("editorial_summary", "editorial_approach", "time_complexity", "space_complexity")
    editorial = None
    if any(k in meta for k in editorial_keys):
        editorial = {
            "summary": meta.get("editorial_summary", ""),
            "approach": meta.get("editorial_approach", ""),
            "timeComplexity": meta.get("time_complexity", ""),
            "spaceComplexity": meta.get("space_complexity", ""),
            "pitfalls": meta.get("pitfalls", []),
        }

    return {
        "slug": folder.name,
        "title": meta["title"],
        "description": (folder / "problem.md").read_text(encoding="utf-8"),
        "difficulty": meta["difficulty"],
        "category": meta.get("category", ""),
        "tags": meta["tags"],
        "constraints": meta.get("constraints", []),
        "starterCode": (folder / "starter.py").read_text(encoding="utf-8"),
        "editorial": editorial,
        "sampleTestCases": samples,
        "testcases": testcases,
    }


def main():
    folders = sorted(p for p in PROBLEMS_DIR.iterdir() if p.is_dir())
    # archiveMissing makes the repo authoritative: pipeline-managed problems
    # removed from the repo are archived on sync (seeded problems untouched).
    bundle = {"problems": [build_problem(f) for f in folders], "archiveMissing": True}
    out = ROOT / "build" / "problems.json"
    out.parent.mkdir(exist_ok=True)
    # Compact separators: the bundle crosses the wire, whitespace is pure bloat.
    out.write_text(json.dumps(bundle, separators=(",", ":")), encoding="utf-8")
    total_cases = sum(len(p["testcases"]) for p in bundle["problems"])
    print(f"wrote {out.relative_to(ROOT)}: {len(bundle['problems'])} problems, {total_cases} testcases")
    return 0


if __name__ == "__main__":
    sys.exit(main())
