Implement binary logistic regression trained with full-batch gradient descent
on the negative log-likelihood.

Start from all-zero weights and bias. Each epoch, with the current parameters:

```
z_i    = dot(w, x_i) + b
p_i    = 1 / (1 + exp(-z_i))          # clip z_i to [-60, 60] first
grad_w = (1/n) * sum((p_i - y_i) * x_i)   (per feature)
grad_b = (1/n) * sum(p_i - y_i)
```

then `w -= lr * grad_w`, `b -= lr * grad_b`. After `epochs` iterations,
predict class 1 for every training point with `p_i >= 0.5`, else 0.

## Input
`{"X": [[float]], "y": [int], "lr": float, "epochs": int}`

## Output
`{"weights": [float], "b": float, "preds": [int]}` - weights and bias rounded
to 4 decimals, preds computed with the final parameters.

## Example
Input: `{"X":[[0],[1],[2],[3]],"y":[0,0,1,1],"lr":0.5,"epochs":2000}`
Output: the learned boundary sits near x = 1.5, so preds are `[0,0,1,1]`.
