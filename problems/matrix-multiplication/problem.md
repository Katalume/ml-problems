Every model you will ever train bottoms out in matrix multiplication.
Implement it once, honestly, before letting numpy do it forever after.

Given `A` of shape `n x m` and `B` of shape `m x p`, compute
`C[i][j] = sum_k A[i][k] * B[k][j]`, rounding each finished entry to 4
decimals.

## Input
`{"A": [[float]], "B": [[float]]}` - shapes always compatible.

## Output
The `n x p` product matrix as JSON.

## Example
Input: `{"A":[[1,2],[3,4]],"B":[[5,6],[7,8]]}`
Output: `[[19.0,22.0],[43.0,50.0]]`
