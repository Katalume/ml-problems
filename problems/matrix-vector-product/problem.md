Every neural-network layer, every linear model prediction, is a matrix-vector product. Given an m x n matrix and a length-n vector, compute y = A x where y_i = sum_j A[i][j] * x[j], rounding each output entry to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"A": [[float]], "x": [float]}`.

## Output
The length-m result vector as JSON.

## Example
Input: `{"A":[[1,2],[3,4],[5,6]],"x":[1,-1]}`
Output: `[-1,-1,-1]`
