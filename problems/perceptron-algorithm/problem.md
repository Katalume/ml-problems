Rosenblatt's perceptron (1958) is the ancestor of every neural network.
Implement its learning rule exactly.

Labels are `-1` or `+1`. Start from zero weights and bias. For each of
`epochs` passes over the data **in the given order**: for sample `(x, y)`, if
`y * (dot(w, x) + b) <= 0` (misclassified, boundary included) update

```
w += lr * y * x      b += lr * y
```

After training, predict every training point: `+1` if `dot(w, x) + b >= 0`
else `-1`.

## Input
`{"X": [[float]], "y": [int], "lr": float, "epochs": int}`

## Output
`{"weights": [float], "b": float, "preds": [int]}` - weights and bias rounded
to 4 decimals.

## Example
Input: `{"X":[[2],[-2]],"y":[1,-1],"lr":1.0,"epochs":3}`
Output: after one update the boundary separates the points; preds `[1,-1]`.
