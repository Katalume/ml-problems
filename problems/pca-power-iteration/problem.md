Principal component analysis finds the direction of maximum variance. Compute
the **first principal component** of a dataset using power iteration - the
same primitive behind large-scale PCA and PageRank.

Procedure (follow it exactly so results are reproducible):

1. Center each column of `X` (subtract the column mean).
2. Form the population covariance matrix `C = (X_c^T X_c) / n` (divide by `n`).
3. Start from `v0 = [1, 1, ..., 1] / sqrt(d)`.
4. Repeat 300 times: `v <- C v`, then normalize `v` to unit length
   (Euclidean norm, accumulate the squared sum in index order).
5. Eigenvalue: `lam = v^T C v`.
6. Sign convention: find the entry of `v` with the largest absolute value
   (ties -> lower index); if it is negative, flip the whole vector.

## Input
`{"X": [[float]]}`

## Output
`{"component": [float], "explained_variance": float}` - the unit eigenvector
and eigenvalue, all rounded to 4 decimals.

## Example
Input: `{"X":[[2.5,2.4],[0.5,0.7],[2.2,2.9],[1.9,2.2],[3.1,3.0],[2.3,2.7],[2.0,1.6],[1.0,1.1],[1.5,1.6],[1.1,0.9]]}`
Output: the classic Lindsay Smith PCA dataset - component approx `[0.6779, 0.7352]`.
