Local alignment finds the best-matching SUBSTRINGS, ignoring everything outside them - the algorithm behind BLAST's core idea. With match +2, mismatch -1, gap -2: dp[i][j] = max(0, diag + s(a_i, b_j), up - 2, left - 2), first row and column all 0. Return the maximum cell value anywhere in the table and its position [i, j] (1-based; ties -> smallest i, then smallest j).

## Input
Your `solve(payload)` function receives: `{"a": str, "b": str}`.

## Output
`{"score": int, "end": [int, int]}`.

## Example
Input: `{"a":"AAXTTT","b":"CCTTTG"}`
Output: `{"score":6,"end":[6,5]}`
