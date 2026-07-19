Gradient boosting fits each new model to the RESIDUALS of the ensemble so far. For 1-D regression: start with F0 = mean(y). For each of T rounds compute residuals r_i = y_i - F(x_i), fit a regression stump - the threshold (midpoint between consecutive distinct sorted x values) minimizing squared error when each side predicts its residual MEAN, ties -> smaller threshold - and update F(x) += lr * stump(x). Return the final training predictions and the training MSE.

## Input
Your `solve(payload)` function receives: `{"x": [float], "y": [float], "T": int, "lr": float}` - at least two distinct x values.

## Output
`{"preds": [float], "mse": float}` - all rounded to 4 decimals.

## Example
Input: `{"x":[1,2,3,4],"y":[1,1,3,3],"T":10,"lr":0.5}`
Output: `{"preds":[1.001,1.001,2.999,2.999],"mse":0.0}`
