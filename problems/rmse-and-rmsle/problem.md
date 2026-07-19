RMSE reports error in the target's units; RMSLE compares relative error and is the standard for skewed positive targets like prices. Given non-negative targets and predictions compute RMSE = sqrt(mean((y-p)^2)) and RMSLE = sqrt(mean((ln(1+y) - ln(1+p))^2)).

## Input
Your `solve(payload)` function receives: `{"y_true": [float], "y_pred": [float]}` - all values >= 0.

## Output
`{"rmse": float, "rmsle": float}`, each rounded to 4 decimals.

## Example
Input: `{"y_true":[10,100,1000],"y_pred":[12,90,1100]}`
Output: `{"rmse":58.0345,"rmsle":0.1263}`
