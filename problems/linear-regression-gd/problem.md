Fit a straight line `y = w*x + b` to one-dimensional data using full-batch
gradient descent on the mean-squared-error loss.

Start from `w = 0, b = 0`. In each epoch compute the predictions with the
**current** parameters, then the gradients

```
dw = (2/n) * sum((pred_i - y_i) * x_i)
db = (2/n) * sum(pred_i - y_i)
```

and update `w -= lr * dw`, `b -= lr * db` (both gradients from the same,
pre-update parameters). Repeat for `epochs` iterations.

## Input
Your `solve(payload)` function receives: `{"X": [float], "y": [float], "lr": float, "epochs": int}`

## Output
A JSON object `{"b": float, "w": float}`, both rounded to 4 decimals.

## Example
Input: `{"X":[1,2,3],"y":[3,5,7],"lr":0.1,"epochs":1000}`
Output: `{"b":1.0,"w":2.0}` - the data is exactly y = 2x + 1.
