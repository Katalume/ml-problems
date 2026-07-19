Andrew Ng's classic anomaly detection recipe: fit an independent Gaussian to each feature on normal data, then flag test points whose joint density falls below epsilon. Fit mu_j and population variance var_j per feature from X_train; for each test point compute p(x) = product over features of the Gaussian density, and flag it (1) when p(x) < epsilon, else 0.

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "X_test": [[float]], "epsilon": float}` - training variances never zero.

## Output
`{"flags": [int], "log_densities": [float]}` - natural-log densities rounded to 4 decimals.

## Example
Input: `{"X_train":[[0],[1],[-1],[0.5],[-0.5]],"X_test":[[0],[10]],"epsilon":0.01}`
Output: `{"flags":[0,1],"log_densities":[-0.5724,-100.5724]}`
