Stochastic gradient descent updates after **every** sample instead of every
pass - noisier but the foundation of modern large-scale training.

Start `w = 0-vector, b = 0`. For each of `epochs` passes over the data **in
the given order**, and for each sample `(x, y)`:

```
r = dot(w, x) + b - y          # residual with current parameters
w_j -= lr * 2 * r * x_j        # for every feature j
b   -= lr * 2 * r
```

## Input
`{"X": [[float]], "y": [float], "lr": float, "epochs": int}`

## Output
`{"weights": [float], "b": float}`, all rounded to 4 decimals.

## Example
Input: `{"X":[[1],[2],[3]],"y":[2,4,6],"lr":0.05,"epochs":50}`
Output: close to `{"weights":[2.0],"b":0.0}` - the data is y = 2x.
