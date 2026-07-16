Multiclass F1 comes in two flavours that answer different questions: **macro**
treats every class as equally important (small classes count fully); **micro**
pools all decisions (dominated by big classes).

With `num_classes` classes, compute one-vs-rest counts per class `c`
(TP, FP, FN), then:

- per-class `F1_c = 2 * TP / (2 * TP + FP + FN)` (0 when the denominator is 0)
- `macro = mean of F1_c over ALL num_classes classes` (absent classes score 0)
- `micro = 2 * sum(TP) / (2 * sum(TP) + sum(FP) + sum(FN))`

## Input
`{"y_true": [int], "y_pred": [int], "num_classes": int}`

## Output
`{"macro": float, "micro": float, "per_class": [float]}` - all rounded to 4
decimals, per_class indexed by class.

## Example
Input: `{"y_true":[0,1,2,0],"y_pred":[0,2,1,0],"num_classes":3}`
Output: `{"macro":0.3333,"micro":0.5,"per_class":[1.0,0.0,0.0]}`
