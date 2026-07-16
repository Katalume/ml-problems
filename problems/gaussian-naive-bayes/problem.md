Naive Bayes stays a top baseline because fitting it is just counting and
averaging. Implement the Gaussian variant.

**Fit** (per class `c`): prior `P(c)` = class frequency; per feature `j`:
mean `mu_cj` and **population** variance `var_cj` (ddof = 0), then apply the
floor `var = max(var, 1e-9)`.

**Predict** for a point `x` in log space:

```
score(c) = ln P(c) + sum_j [ -0.5 * ln(2*pi*var_cj) - (x_j - mu_cj)^2 / (2*var_cj) ]
```

Return the class with the highest score; on ties, the smallest class index.

## Input
`{"X_train": [[float]], "y_train": [int], "X_test": [[float]]}` - labels are
0..k-1.

## Output
A JSON list of predicted labels for the test points.

## Example
Input: `{"X_train":[[1],[1.2],[8],[8.2]],"y_train":[0,0,1,1],"X_test":[[1.1],[7.9]]}`
Output: `[0,1]`
