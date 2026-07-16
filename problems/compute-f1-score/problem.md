The F1 score is the harmonic mean of precision and recall and is the default
metric for imbalanced binary classification.

Given the true binary labels and a model's predicted labels, compute:

- precision `p = TP / (TP + FP)` (0 if the denominator is 0)
- recall `r = TP / (TP + FN)` (0 if the denominator is 0)
- `F1 = 2 * p * r / (p + r)` (0 if `p + r == 0`)

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int]}` with 0/1 labels.

## Output
A single JSON number - the F1 score rounded to 4 decimals.

## Example
Input: `{"y_true":[1,0,1,1],"y_pred":[1,0,0,1]}`
Output: `0.8` - p = 1.0, r = 2/3, harmonic mean 0.8.
