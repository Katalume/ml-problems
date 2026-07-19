Cross-entropy is THE training loss of every classifier network. Given integer class labels and per-sample probability rows (each row sums to 1), compute the mean of -ln(p[label]) after clipping each selected probability into [1e-15, 1 - 1e-15]. Also return the index of the worst sample (largest per-sample loss, ties -> smaller index).

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "probs": [[float]]}`.

## Output
`{"loss": float, "worst": int}` (loss rounded to 4 decimals).

## Example
Input: `{"y_true":[0,2],"probs":[[0.7,0.2,0.1],[0.1,0.1,0.8]]}`
Output: `{"loss":0.2899,"worst":0}`
