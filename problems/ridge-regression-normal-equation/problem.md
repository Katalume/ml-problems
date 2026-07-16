Ridge regression adds an L2 penalty that makes the normal equation always
solvable. Solve it exactly.

Augment every sample with a leading 1 (the bias feature), giving the matrix
`Z` of shape `n x (d+1)`. Then solve

```
(Z^T Z + alpha * I) beta = Z^T y
```

with Gaussian elimination using **partial pivoting** (choose the row with the
largest absolute pivot). Note: in this contract the penalty applies to every
coefficient **including the bias** - the identity is full size.

## Input
`{"X": [[float]], "y": [float], "alpha": float}`

## Output
A JSON list `beta = [b, w_1, ..., w_d]`, every value rounded to 4 decimals.

## Example
Input: `{"X":[[0],[1],[2],[3]],"y":[1,3,5,7],"alpha":0.0001}`
Output: `[1.0,2.0]` (within rounding) - the data is y = 2x + 1.
