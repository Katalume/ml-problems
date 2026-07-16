Distance matrices power k-NN, clustering, and kernel methods. Compute the full
pairwise Euclidean distance matrix of a point set.

Entry `(i, j)` is `sqrt(sum_k (X[i][k] - X[j][k])^2)`. The matrix is symmetric
with zeros on the diagonal - compute it exactly and round each entry to 4
decimals at the end.

## Input
`{"X": [[float]]}`

## Output
The `n x n` distance matrix as JSON, entries rounded to 4 decimals.

## Example
Input: `{"X":[[0,0],[3,4]]}`
Output: `[[0.0,5.0],[5.0,0.0]]`
