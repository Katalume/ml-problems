Euclidean is not the only distance that matters: Manhattan (L1) sums absolute coordinate differences and is robust for high-dimensional sparse data, while Chebyshev (L-infinity) takes the single largest coordinate difference - the metric of a chess king. Compute both between two equal-length vectors.

## Input
Your `solve(payload)` function receives: `{"a": [float], "b": [float]}`.

## Output
`{"manhattan": float, "chebyshev": float}`, each rounded to 4 decimals.

## Example
Input: `{"a":[0,3,-2],"b":[4,0,1]}`
Output: `{"manhattan":10,"chebyshev":4}`
