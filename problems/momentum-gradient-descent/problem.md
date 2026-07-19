Momentum turns gradient descent into a heavy ball that plows through ravines and small bumps. Minimize the quadratic f(x) = 0.5*a*x^2 + b*x (gradient a*x + b) starting from x0 with velocity 0: each step v = beta*v - lr*grad(x), then x = x + v. Run exactly `steps` iterations and return the trajectory's final x, final velocity, and the loss f(x) at the end.

## Input
Your `solve(payload)` function receives: `{"a": float, "b": float, "x0": float, "lr": float, "beta": float, "steps": int}` with a > 0.

## Output
`{"x": float, "v": float, "loss": float}`, all rounded to 6 decimals.

## Example
Input: `{"a":2.0,"b":-4.0,"x0":10.0,"lr":0.1,"beta":0.9,"steps":50}`
Output: `{"x":1.756013,"v":0.23191,"loss":-3.94047}`
