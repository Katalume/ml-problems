Adam is the default optimizer of deep learning; implement its exact update on a 1-D quadratic. Minimize f(x) = 0.5*a*x^2 + b*x (gradient g = a*x + b) from x0 with m = v = 0, beta1 = 0.9, beta2 = 0.999, eps = 1e-8. At step t = 1..steps: m = b1*m + (1-b1)*g; v = b2*v + (1-b2)*g^2; m_hat = m/(1-b1^t); v_hat = v/(1-b2^t); x -= lr * m_hat/(sqrt(v_hat)+eps). Return final x, m, v.

## Input
Your `solve(payload)` function receives: `{"a": float, "b": float, "x0": float, "lr": float, "steps": int}`.

## Output
`{"x": float, "m": float, "v": float}`, all rounded to 6 decimals.

## Example
Input: `{"a":1.0,"b":0.0,"x0":5.0,"lr":0.1,"steps":100}`
Output: `{"x":-0.039004,"m":0.014492,"v":0.427018}`
