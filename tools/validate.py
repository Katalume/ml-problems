#!/usr/bin/env python3
"""Validate every problem folder in problems/.

Checks, per problem:
  1. meta.yaml parses, satisfies the schema, and uses an approved category.
  2. Folder name == slug, unique across the catalog.
  3. problem.md, starter.py, solution.py, testcases.json all present.
  4. starter.py and solution.py honour the EXECUTION CONTRACT of the in-browser
     runner (frontend/public/python-runner.worker.mjs):
       - define a callable solve(payload)
       - import only sandbox-approved standard-library modules (no sys, no io)
       - no stdin/stdout usage
  5. Testcase counts match the difficulty policy: Easy 5-10, Medium 20-30,
     Hard 40-80; at least one public (sample) case; IO strings within 1 MB.
  6. solution.py's solve(), fed each testcase's parsed input, must reproduce
     the stored expectedOutput under the runner's own comparison (JSON parsed,
     floats compared with 1e-6 tolerance, recursive over lists/dicts).

Usage:
  python3 tools/validate.py            # validate everything
  python3 tools/validate.py <slug>...  # validate specific problems

Exit code 0 = catalog is sound; 1 = at least one failure.
No third-party dependencies.
"""
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_DIR = ROOT / "problems"

DIFFICULTY_POLICY = {"Easy": (5, 10), "Medium": (20, 30), "Hard": (40, 80)}
REQUIRED_FILES = ["meta.yaml", "problem.md", "starter.py", "solution.py", "testcases.json"]
REQUIRED_META = ["title", "difficulty", "category", "tags", "time_limit", "memory_limit"]
APPROVED_CATEGORIES = {
    "Supervised Learning", "Unsupervised Learning", "Data Preprocessing",
    "Model Evaluation", "NLP",
}
# Mirror of _safe_modules in the browser runner.
SAFE_MODULES = {
    "bisect", "collections", "decimal", "fractions", "functools", "heapq",
    "itertools", "json", "math", "random", "re", "statistics", "string",
}

MAX_IO_BYTES = 1_048_576

# Runs a solution the same way the browser harness does and prints the
# canonical JSON of the result (floats rounded to 8, like the runner).
HARNESS = r'''
import builtins, json, math, sys

_safe_modules = {
    "bisect", "collections", "decimal", "fractions", "functools", "heapq",
    "itertools", "json", "math", "random", "re", "statistics", "string",
}
_original_import = builtins.__import__

def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    root = name.split(".", 1)[0]
    if level != 0 or root not in _safe_modules:
        raise ImportError(f"Module '{root}' is not available in the practice sandbox")
    return _original_import(name, globals, locals, fromlist, level)

_safe_builtins = dict(vars(builtins))
for _name in ("breakpoint", "compile", "eval", "exec", "exit", "help",
              "input", "open", "quit"):
    _safe_builtins.pop(_name, None)
_safe_builtins["__import__"] = _safe_import

src = open(sys.argv[1], encoding="utf-8").read()
ns = {"__builtins__": _safe_builtins, "__name__": "katalume_solution"}
exec(compile(src, "solution.py", "exec"), ns, ns)
solve = ns.get("solve")
if not callable(solve):
    print("NO_SOLVE", file=sys.stderr); sys.exit(3)
def jsonable(v):
    if isinstance(v, (tuple, list)):
        return [jsonable(x) for x in v]
    if isinstance(v, dict):
        return {str(k): jsonable(x) for k, x in v.items()}
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ValueError("non-finite float")
        return round(v, 8)
    if v is None or isinstance(v, (str, int, bool)):
        return v
    raise TypeError(type(v).__name__)
payload = json.loads(sys.stdin.read())
print(json.dumps(jsonable(solve(payload)), separators=(",", ":")))
'''


def close(actual, expected):
    """The runner's comparison: numeric 1e-6 tolerance, recursive containers."""
    if isinstance(actual, bool) or isinstance(expected, bool):
        return actual == expected
    if isinstance(actual, (int, float)) and isinstance(expected, (int, float)):
        return math.isclose(float(actual), float(expected), rel_tol=1e-6, abs_tol=1e-6)
    if isinstance(actual, list) and isinstance(expected, list):
        return len(actual) == len(expected) and all(close(a, e) for a, e in zip(actual, expected))
    if isinstance(actual, dict) and isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(close(actual[k], expected[k]) for k in actual)
    return actual == expected


def parse_meta(path):
    """Parse the flat YAML subset used by meta.yaml (scalars + lists)."""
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


def lint_contract(code, label, errors):
    """Enforce the browser sandbox contract on a source file (AST-based, so
    multi-imports like `import json, sys` and aliased forms are all caught)."""
    import ast
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        errors.append(f"{label}: syntax error: {exc}")
        return
    has_solve = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".", 1)[0]
                if root not in SAFE_MODULES:
                    errors.append(f"{label}: imports '{root}' which the runner sandbox blocks")
        elif isinstance(node, ast.ImportFrom):
            if node.level != 0:
                errors.append(f"{label}: relative imports are blocked by the sandbox")
            else:
                root = (node.module or "").split(".", 1)[0]
                if root not in SAFE_MODULES:
                    errors.append(f"{label}: imports '{root}' which the runner sandbox blocks")
        elif isinstance(node, ast.FunctionDef) and node.name == "solve":
            has_solve = True
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
                and node.func.id in ("print", "input", "open", "eval", "exec", "compile"):
            errors.append(f"{label}: calls {node.func.id}() which the sandbox removes")
    if not has_solve:
        errors.append(f"{label}: must define solve(payload)")


def validate_problem(folder, harness_path, seen_slugs, errors):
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
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        fail("slug must be kebab-case")

    title = str(meta.get("title", ""))
    if not title or len(title) > 160:
        fail("title must be 1-160 characters")
    if meta.get("category") not in APPROVED_CATEGORIES:
        fail(f"category {meta.get('category')!r} not in {sorted(APPROVED_CATEGORIES)}")
    difficulty = meta.get("difficulty")
    if difficulty not in DIFFICULTY_POLICY:
        fail(f"difficulty must be one of {sorted(DIFFICULTY_POLICY)}, got {difficulty!r}")
        return
    tags = meta.get("tags")
    if not isinstance(tags, list) or not tags or not all(
            isinstance(t, str) and 0 < len(t) <= 50 for t in tags):
        fail("tags must be a non-empty list of strings <= 50 chars")
    if not (0.1 <= float(meta.get("time_limit", 0)) <= 30):
        fail("time_limit must be within 0.1-30 seconds")
    if not (16000 <= int(meta.get("memory_limit", 0)) <= 512000):
        fail("memory_limit must be within 16000-512000 KB")

    statement = (folder / "problem.md").read_text(encoding="utf-8")
    if len(statement.strip()) < 200:
        fail("problem.md looks too thin (<200 chars) for a furnished problem")
    if "stdin" in statement or "stdout" in statement:
        fail("problem.md still references stdin/stdout — the contract is solve(payload)")

    starter = (folder / "starter.py").read_text(encoding="utf-8")
    solution_code = (folder / "solution.py").read_text(encoding="utf-8")
    lint_contract(starter, "starter.py", lambda_errors := [])
    lint_contract(solution_code, "solution.py", lambda_errors)
    for e in lambda_errors:
        fail(e)
    if lambda_errors:
        return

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
            json.loads(tc["input"])
            expected = json.loads(tc["expectedOutput"])
        except json.JSONDecodeError:
            fail(f"testcase {i}: input/expectedOutput must be valid JSON")
            continue
        try:
            proc = subprocess.run(
                [sys.executable, str(harness_path), str(solution)],
                input=tc["input"],
                capture_output=True,
                text=True,
                timeout=max(float(meta.get("time_limit", 2)) * 4, 10.0),
            )
        except subprocess.TimeoutExpired:
            fail(f"testcase {i}: reference solution timed out")
            continue
        if proc.returncode != 0:
            fail(f"testcase {i}: solution failed: {proc.stderr.strip()[:300]}")
            continue
        actual = json.loads(proc.stdout)
        if not close(actual, expected):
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
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as fh:
        fh.write(HARNESS)
        harness_path = fh.name
    for folder in folders:
        validate_problem(folder, harness_path, seen, errors)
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
