Plain accuracy lies on imbalanced data: predicting the majority class scores high while missing every rare positive. Balanced accuracy fixes this by averaging per-class recall. For binary labels compute recall of class 1 (TPR) and recall of class 0 (TNR) and return their mean; a class with no samples contributes recall 0.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int]}` with 0/1 labels.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"y_true":[1,1,1,1,0],"y_pred":[1,1,1,1,1]}`
Output: `0.5`
