Every hand-written backprop deserves a numerical gradient check - the classic
debugging ritual of deep learning.

The function is the quadratic `f(x) = 0.5 * x^T A x + b^T x` (A symmetric),
whose analytic gradient is `A x + b`. Estimate the gradient numerically with
**central differences** using `h = 1e-5`:

```
g_i = ( f(x + h * e_i) - f(x - h * e_i) ) / (2h)
```

## Input
`{"A": [[float]], "b": [float], "x": [float]}`

## Output
`{"numerical": [float], "analytical": [float], "max_diff": float}` - gradients
rounded to 4 decimals, `max_diff` (the max absolute elementwise difference of
the unrounded gradients) rounded to 6.

## Example
Input: `{"A":[[2,0],[0,2]],"b":[1,1],"x":[1,1]}`
Output: `{"numerical":[3.0,3.0],"analytical":[3.0,3.0],"max_diff":0.0}` (diff ~1e-10).
