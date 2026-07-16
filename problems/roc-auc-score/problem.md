ROC AUC measures ranking quality: the probability that a randomly chosen
positive sample receives a higher score than a randomly chosen negative one.

Compute it exactly with the pair formulation:

```
AUC = [ sum over (pos, neg) pairs of  1 if s_pos > s_neg,  0.5 if s_pos == s_neg ]
      / (n_pos * n_neg)
```

## Input
`{"y_true": [int], "scores": [float]}` - binary labels (both classes present)
and real-valued scores.

## Output
A single JSON number - the AUC rounded to 4 decimals.

## Example
Input: `{"y_true":[0,0,1,1],"scores":[0.1,0.4,0.35,0.8]}`
Output: `0.75`
