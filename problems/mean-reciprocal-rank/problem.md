Search evaluation often cares about one thing: how far down is the FIRST correct answer? For each query, find the 1-based rank of the first relevant item in its ranking and score 1/rank - or 0 if no relevant item appears at all. MRR is the mean of these reciprocal ranks over all queries.

## Input
Your `solve(payload)` function receives: `{"rankings": [[int]], "relevant": [[int]]}` - parallel per-query lists.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"rankings":[[5,1,2],[8,9]],"relevant":[[1],[7]]}`
Output: `0.25`
