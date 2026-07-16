# Problem schema reference

## meta.yaml

Flat YAML (scalars and simple lists only — parsed by `tools/validate.py`
without third-party libraries).

| Key | Required | Notes |
|-----|----------|-------|
| `title` | yes | ≤160 chars, shown in lists and the arena header |
| `difficulty` | yes | `Easy` \| `Medium` \| `Hard` (drives the testcase policy) |
| `category` | yes | One of the site's topic groups, e.g. `Supervised Learning`, `Data Preprocessing`, `Model Evaluation`, `Unsupervised Learning`, `NLP` |
| `tags` | yes | Non-empty list, each ≤50 chars |
| `time_limit` | yes | Seconds per testcase, 0.1–30 |
| `memory_limit` | yes | KB per testcase, 16000–512000 |
| `constraints` | no | List of constraint strings shown under the statement |
| `editorial_summary` | no | One-paragraph solution summary (unlocked after accept) |
| `editorial_approach` | no | Longer walkthrough |
| `time_complexity` | no | e.g. `O(n log n)` |
| `space_complexity` | no | e.g. `O(n)` |
| `pitfalls` | no | List of common mistakes |

Example:

```yaml
title: Compute F1 Score from Scratch
difficulty: Easy
category: Model Evaluation
tags: [metrics, classification]
time_limit: 2
memory_limit: 128000
constraints:
  - 1 <= len(y_true) == len(y_pred) <= 10^5
  - labels are 0 or 1
editorial_summary: Count TP/FP/FN in one pass, then apply the harmonic mean.
time_complexity: O(n)
space_complexity: O(1)
pitfalls:
  - Dividing by zero when there are no positive predictions
```

## problem.md

Markdown statement rendered in the arena. Structure by convention:

```markdown
Short task description (1–3 paragraphs).

## Input
Shape of the JSON object on stdin.

## Output
The shape of solve()'s return value (floats rounded to 4 decimals).

## Example
Input / output pair with a short explanation.
```

## starter.py / solution.py

- Define `solve(payload)` — `payload` is the parsed JSON input; return the
  answer directly (JSON-serializable).
- Round floats with `round(x, 4)` before returning.
- No `sys`, no stdin/stdout, no `print`; imports limited to the runner
  sandbox allowlist (json, math, re, collections, itertools, functools,
  heapq, bisect, random, statistics, string, decimal, fractions).
- Deterministic (no wall-clock, no unseeded randomness).
- `solution.py` must pass every testcase under the runner's comparison
  (JSON-parsed, 1e-6 float tolerance) — CI enforces this.

## testcases.json

JSON array. Each element:

| Field | Required | Notes |
|-------|----------|-------|
| `input` | yes | JSON string passed (parsed) to solve() as `payload` |
| `expectedOutput` | yes | JSON string of the expected return value (1e-6 float tolerance) |
| `isPublic` | no | `true` → shown as a sample in the arena (≥1 per problem) |
| `explanation` | no | Shown next to public samples |

Testcase counts: Easy 5–10, Medium 20–30, Hard 40–80. Both strings ≤1 MB.
