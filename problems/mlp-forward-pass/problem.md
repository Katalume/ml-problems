Before autograd, understand the forward pass. Run a two-layer MLP classifier
by hand.

For each input row `x` (length `d`):

```
hidden_j = relu( sum_i W1[j][i] * x[i] + b1[j] )        j = 0..h-1
logit_c  = sum_j W2[c][j] * hidden_j + b2[c]            c = 0..k-1
probs    = softmax(logits)      # stable: subtract max(logits) first
pred     = smallest index attaining the max probability
```

## Input
`{"W1": [[float]], "b1": [float], "W2": [[float]], "b2": [float], "X": [[float]]}`
(`W1` is `h x d`, `W2` is `k x h`.)

## Output
`{"probs": [[float]], "preds": [int]}` - probabilities rounded to 4 decimals.

## Example
Input: `{"W1":[[1,0],[0,1]],"b1":[0,0],"W2":[[1,0],[0,1]],"b2":[0,0],"X":[[2,1]]}`
Output: `{"probs":[[0.7311,0.2689]],"preds":[0]}`
