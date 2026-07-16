#!/usr/bin/env python3
"""Validate every problem folder in problems/.

Checks, per problem:
  1. meta.yaml parses and satisfies the schema (see SCHEMA.md).
  2. Folder name == slug, unique across the catalog.
  3. problem.md, starter.py, solution.py, testcases.json all present.
  4. Testcase count matches the difficulty policy:
       Easy 5-10, Medium 20-30, Hard 40-80.
  5. At least one public (sample) testcase.
  6. solution.py, run with each testcase's input on stdin, prints EXACTLY the
     stored expectedOutput (whitespace-trimmed compare, same as the judge).

Usage:
  python3 tools/validate.py            # validate everything
  python3 tools/validate.py <slug>...  # validate specific problems

Exit code 0 = catalog is sound; 1 = at least one failure.
No third-party dependencies: meta.yaml uses a flat key/value + list subset of
YAML parsed here directly, so CI needs nothing beyond CPython.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_DIR = ROOT / "problems"

DIFFICULTY_POLICY = {"Easy": (5, 10), "Medium": (20, 30), "Hard": (40, 80)}
REQUIRED_FILES = ["meta.yaml", "problem.md", "starter.py", "solution.py", "testcases.json"]
REQUIRED_META = ["title", "difficulty", "category", "tags", "time_limit", "memory_limit"]
MAX_IO_BYTES = 1_048_576  # backend Testcase maxlength


def parse_meta(path):
    """Parse the flat YAML subset used by meta.yaml (scalars + inline/block lists)."""
    meta, current_list_key = {}, None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") and current_list_key:
            meta[current_list_key].append(line[4:].strip().strip("'\""))
            continue
        current_list_key = None
        if ":" not in line:
            raise ValueError(f"unparseable line: {raw!r}")
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if not value:
            meta[key], current_list_key = [], key
        elif value.startswith("[") and value.endswith("]"):
            meta[key] = [v.strip().strip("'\"") for v in value[1:-1].split(",") if v.strip()]
        else:
            value = value.strip("'\"")
            try:
                meta[key] = int(value)
            except ValueError:
                try:
                    meta[key] = float(value)
                except ValueError:
                    meta[key] = value
    return meta


def run_solution(solution, stdin_text, time_limit):
    proc = subprocess.run(
        [sys.executable, str(solution)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=max(float(time_limit) * 4, 10.0),
    )
    return proc


def validate_problem(folder, seen_slugs, errors):
    slug = folder.name
    fail = lambda msg: errors.append(f"[{slug}] {msg}")

    for name in REQUIRED_FILES:
        if not (folder / name).is_file():
            fail(f"missing {name}")
            return

    try:
        meta = parse_meta(folder / "meta.yaml")
    except ValueError as exc:
        fail(f"meta.yaml: {exc}")
        return

    for key in REQUIRED_META:
        if key not in meta:
            fail(f"meta.yaml missing key: {key}")
    if meta.get("slug", slug) != slug:
        fail(f"meta slug {meta.get('slug')!r} != folder name")
    if slug in seen_slugs:
        fail("duplicate slug")
    seen_slugs.add(slug)

    difficulty = meta.get("difficulty")
    if difficulty not in DIFFICULTY_POLICY:
        fail(f"difficulty must be one of {sorted(DIFFICULTY_POLICY)}, got {difficulty!r}")
        return
    if not isinstance(meta.get("tags"), list) or not meta["tags"]:
        fail("tags must be a non-empty list")
    if not (0.1 <= float(meta.get("time_limit", 0)) <= 30):
        fail("time_limit must be within 0.1-30 seconds")
    if not (16000 <= int(meta.get("memory_limit", 0)) <= 512000):
        fail("memory_limit must be within 16000-512000 KB")

    statement = (folder / "problem.md").read_text(encoding="utf-8")
    if len(statement.strip()) < 200:
        fail("problem.md looks too thin (<200 chars) for a furnished problem")

    try:
        testcases = json.loads((folder / "testcases.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"testcases.json: invalid JSON ({exc})")
        return
    if not isinstance(testcases, list):
        fail("testcases.json must be a JSON array")
        return

    lo, hi = DIFFICULTY_POLICY[difficulty]
    if not (lo <= len(testcases) <= hi):
        fail(f"{difficulty} requires {lo}-{hi} testcases, found {len(testcases)}")
    if not any(tc.get("isPublic") for tc in testcases):
        fail("needs at least one public (sample) testcase")

    solution = folder / "solution.py"
    for i, tc in enumerate(testcases):
        if not isinstance(tc.get("input"), str) or not isinstance(tc.get("expectedOutput"), str):
            fail(f"testcase {i}: input/expectedOutput must be strings")
            continue
        if len(tc["input"]) > MAX_IO_BYTES or len(tc["expectedOutput"]) > MAX_IO_BYTES:
            fail(f"testcase {i}: exceeds 1MB IO limit")
            continue
        try:
            proc = run_solution(solution, tc["input"], meta.get("time_limit", 2))
        except subprocess.TimeoutExpired:
            fail(f"testcase {i}: reference solution timed out")
            continue
        if proc.returncode != 0:
            fail(f"testcase {i}: solution crashed: {proc.stderr.strip()[:300]}")
            continue
        if proc.stdout.strip() != tc["expectedOutput"].strip():
            fail(
                f"testcase {i}: output mismatch\n"
                f"    expected: {tc['expectedOutput'].strip()[:200]}\n"
                f"    got:      {proc.stdout.strip()[:200]}"
            )


def main():
    wanted = set(sys.argv[1:])
    folders = sorted(p for p in PROBLEMS_DIR.iterdir() if p.is_dir())
    if wanted:
        folders = [p for p in folders if p.name in wanted]
        missing = wanted - {p.name for p in folders}
        if missing:
            print(f"unknown problem(s): {', '.join(sorted(missing))}")
            return 1
    if not folders:
        print("no problems found under problems/")
        return 1

    errors, seen = [], set()
    for folder in folders:
        validate_problem(folder, seen, errors)
        status = "FAIL" if any(e.startswith(f"[{folder.name}]") for e in errors) else "ok"
        print(f"  {status:4}  {folder.name}")

    if errors:
        print(f"\n{len(errors)} problem(s) found:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"\nAll {len(folders)} problems valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
