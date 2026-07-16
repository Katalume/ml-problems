Softmax converts a vector of raw scores (logits) into a probability
distribution - it sits at the output of nearly every classifier. The naive
formula overflows on big logits, so implement the **stable** version:

```
m = max(logits)
p_i = exp(x_i - m) / sum_j exp(x_j - m)
```

## Input
`{"logits": [float]}`

## Output
A JSON list of probabilities, each rounded to 4 decimals.

## Example
Input: `{"logits":[1.0,2.0,3.0]}`
Output: `[0.09,0.2447,0.6652]`
