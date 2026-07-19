Global sequence alignment underlies bioinformatics and spelling correction alike. With match score +1, mismatch -1 and gap -2, fill the DP table dp[i][j] = best score aligning a[:i] with b[:j] (dp[i][0] = -2i, dp[0][j] = -2j). Traceback from dp[m][n] preferring, on ties, diagonal over up (gap in b) over left (gap in a). Return the optimal score and the two gapped strings ('-' for gaps).

## Input
Your `solve(payload)` function receives: `{"a": str, "b": str}`.

## Output
`{"score": int, "aligned_a": str, "aligned_b": str}`.

## Example
Input: `{"a":"GATT","b":"GCAT"}`
Output: `{"score":0,"aligned_a":"GATT","aligned_b":"GCAT"}`
