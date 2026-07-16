Support vector machines maximize the margin; with hinge loss they train by
plain (sub)gradient descent.

Labels are `-1/+1`. Minimize

```
L = (lambda/2) * ||w||^2 + (1/n) * sum_i max(0, 1 - y_i * (w.x_i + b))
```

Start `w = 0, b = 0`. Each epoch, with the **current** parameters, the
violator set is `V = { i : y_i * (w.x_i + b) < 1 }` (strict). Then

```
w -= lr * ( lambda * w - (1/n) * sum_{i in V} y_i * x_i )
b -= lr * ( -(1/n) * sum_{i in V} y_i )        # bias not regularized
```

Run `epochs` iterations; then predict every training point (`>= 0 -> +1`).

## Input
`{"X": [[float]], "y": [int], "lr": float, "lam": float, "epochs": int}`

## Output
`{"weights": [float], "b": float, "preds": [int]}` - rounded to 4 decimals.

## Example
Input: `{"X":[[2],[-2]],"y":[1,-1],"lr":0.1,"lam":0.01,"epochs":100}`
Output: a positive weight separating the two points; preds `[1,-1]`.
