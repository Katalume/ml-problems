The Frobenius norm - the square root of the sum of squared entries - is how you measure the size of a matrix or the distance between two of them, and it is the quantity matrix-factorization recommenders minimise. Given two same-shape matrices, compute ||A||_F, ||B||_F and ||A-B||_F.

## Input
Your `solve(payload)` function receives: `{"A": [[float]], "B": [[float]]}` (same shape).

## Output
`{"norm_a": float, "norm_b": float, "distance": float}`, rounded to 4 decimals.

## Example
Input: `{"A":[[1,2],[3,4]],"B":[[1,2],[3,0]]}`
Output: `{"norm_a":5.4772,"norm_b":3.7417,"distance":4.0}`
