Transpose and trace appear in every derivation you will ever read - X^T X, tr(AB), covariance symmetry. Given a matrix, return its transpose and, when the matrix is square, its trace (sum of diagonal entries); return null for the trace otherwise.

## Input
Your `solve(payload)` function receives: `{"A": [[float]]}`.

## Output
`{"transpose": [[float]], "trace": float | null}` (trace rounded to 4 decimals).

## Example
Input: `{"A":[[1,2,3],[4,5,6]]}`
Output: `{"transpose":[[1,4],[2,5],[3,6]],"trace":null}`
