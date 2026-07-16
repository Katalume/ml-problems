Mean squared error and mean absolute error are the two workhorse regression
metrics - MSE punishes large mistakes quadratically, MAE reads directly in the
target's units.

Given true targets and predictions, compute both:

```
MSE = (1/n) * sum((y_i - p_i)^2)
MAE = (1/n) * sum(|y_i - p_i|)
```

## Input
`{"y_true": [float], "y_pred": [float]}`

## Output
`{"mse": float, "mae": float}`, each rounded to 4 decimals.

## Example
Input: `{"y_true":[1,2,3],"y_pred":[1,2,5]}`
Output: `{"mse":1.3333,"mae":0.6667}`
