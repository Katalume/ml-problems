Weighted least squares lets each observation vote with its own confidence -
heteroscedastic data, importance sampling, and boosting all need it.

Augment each sample with a leading 1 (bias). With diagonal weights `w`, solve
the weighted normal equations

```
(Z^T W Z) beta = Z^T W y
```

by Gaussian elimination with **partial pivoting** (largest absolute pivot).
The testcases always define a unique solution.

## Input
`{"X": [[float]], "y": [float], "weights": [float]}`

## Output
`beta = [b, w_1, ..., w_d]` as a JSON list, each value rounded to 4 decimals.

## Example
Input: `{"X":[[0],[1],[2]],"y":[1,3,5],"weights":[1,1,1]}`
Output: `[1.0,2.0]` - unweighted case recovers y = 2x + 1.
