The longest common subsequence is diff's engine and a core string-similarity measure. Fill dp[i][j] = LCS length of a[:i], b[:j] (match: diag+1; else max(up, left)). Recover ONE canonical LCS by tracing back from dp[m][n]: on a character match take the diagonal; otherwise move UP when dp[i-1][j] >= dp[i][j-1], else LEFT. Return the length and that canonical string.

## Input
Your `solve(payload)` function receives: `{"a": str, "b": str}`.

## Output
`{"length": int, "lcs": str}`.

## Example
Input: `{"a":"ABCBDAB","b":"BDCABA"}`
Output: `{"length":4,"lcs":"BCBA"}`
