Forecasting teams live on percentage errors. Compute MAPE = mean(|y-p| / |y|) * 100 over strictly nonzero targets, and SMAPE = mean(2*|y-p| / (|y|+|p|)) * 100 with terms where |y|+|p| = 0 contributing 0 - the symmetric variant that tolerates zeros.

## Input
Your `solve(payload)` function receives: `{"y_true": [float], "y_pred": [float]}` - y_true never zero.

## Output
`{"mape": float, "smape": float}`, percentages rounded to 4 decimals.

## Example
Input: `{"y_true":[100,200],"y_pred":[110,180]}`
Output: `{"mape":10.0,"smape":10.0251}`
