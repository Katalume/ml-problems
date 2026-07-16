The covariance matrix is the summary statistic behind PCA, Gaussian models,
and portfolio theory; correlation is its scale-free twin.

Given a data matrix (rows = samples), compute the **sample** covariance
matrix (normalize by `n - 1`, the numpy/pandas default):

```
cov[a][b] = sum_i (X[i][a] - mean_a) * (X[i][b] - mean_b) / (n - 1)
```

and the correlation matrix `corr[a][b] = cov[a][b] / (std_a * std_b)` where
`std_a = sqrt(cov[a][a])`. No column is constant.

## Input
`{"X": [[float]]}`

## Output
`{"cov": [[float]], "corr": [[float]]}` - every entry rounded to 4 decimals.

## Example
Input: `{"X":[[1,2],[2,4],[3,6]]}`
Output: `{"cov":[[1.0,2.0],[2.0,4.0]],"corr":[[1.0,1.0],[1.0,1.0]]}`
