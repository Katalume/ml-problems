Precision and recall decompose a classifier's errors: precision counts false
alarms, recall counts misses. Every serious evaluation reports both.

Given binary true labels and predictions compute:

```
precision = TP / (TP + FP)   (0 if the denominator is 0)
recall    = TP / (TP + FN)   (0 if the denominator is 0)
```

## Input
`{"y_true": [int], "y_pred": [int]}` with 0/1 labels.

## Output
`{"precision": float, "recall": float}`, each rounded to 4 decimals.

## Example
Input: `{"y_true":[1,0,1,1],"y_pred":[1,1,0,1]}`
Output: `{"precision":0.6667,"recall":0.6667}`
