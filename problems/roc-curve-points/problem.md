The ROC curve plots the trade-off between true-positive rate and
false-positive rate at every possible threshold - AUC is just the area under
it.

Sort samples by score **descending**. Sweep thresholds at each **distinct**
score: after consuming all samples of one score value, record the point

```
(FPR, TPR) = (FP / n_neg, TP / n_pos)
```

The curve starts at `(0.0, 0.0)` and necessarily ends at `(1.0, 1.0)`.

## Input
`{"y_true": [int], "scores": [float]}`

## Output
`{"fpr": [float], "tpr": [float]}` - both rounded to 4 decimals per point.

## Example
Input: `{"y_true":[0,0,1,1],"scores":[0.1,0.4,0.35,0.8]}`
Output: `{"fpr":[0.0,0.0,0.5,0.5,1.0],"tpr":[0.0,0.5,0.5,1.0,1.0]}`
