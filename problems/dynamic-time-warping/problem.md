Euclidean distance fails when two series are out of phase; dynamic time
warping aligns them elastically before measuring - the classic similarity for
speech, gestures and sensor traces.

With local cost `|a_i - b_j|`, compute the DTW distance:

```
dp[0][0] = 0;  dp[i][0] = dp[0][j] = infinity  (i, j > 0)
dp[i][j] = |a[i-1] - b[j-1]| + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
```

The answer is `dp[len(a)][len(b)]`.

## Input
`{"a": [float], "b": [float]}`

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"a":[1,2,3],"b":[1,2,2,3]}`
Output: `0.0` - the warping path absorbs the repeated 2.
