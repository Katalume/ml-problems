The Minkowski distance (sum |ai-bi|^p)^(1/p) generalises the familiar metrics: p=1 gives Manhattan, p=2 Euclidean, and large p approaches Chebyshev. Compute it for two equal-length vectors and a given p >= 1, rounding to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"a": [float], "b": [float], "p": float}` with p >= 1.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"a":[0,0],"b":[3,4],"p":2}`
Output: `5.0`
