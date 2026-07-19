Squared error lets one outlier hijack the fit; absolute error ignores gradient magnitude. Huber loss switches between them at threshold delta. Fit y = w*x + b with full-batch gradient descent from w = b = 0: for residual r = pred - y, the loss gradient factor is r when |r| <= delta, else delta*sign(r). Use dw = mean(g*x), db = mean(g) with g computed per sample from CURRENT parameters, stepping both by lr each epoch.

## Input
Your `solve(payload)` function receives: `{"x": [float], "y": [float], "delta": float, "lr": float, "epochs": int}`.

## Output
`{"w": float, "b": float}`, rounded to 4 decimals.

## Example
Input: `{"x":[0,1,2,3,4],"y":[1,3,5,7,100],"delta":1.0,"lr":0.05,"epochs":400}`
Output: `{"w":2.4974,"b":0.5055}`
