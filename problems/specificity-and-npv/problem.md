Precision and recall describe the positive class; medical screening cares equally about the negatives. Compute specificity = TN/(TN+FP) - how many actual negatives were correctly cleared - and negative predictive value NPV = TN/(TN+FN) - how trustworthy a negative call is. Each is 0 when its denominator is 0.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int]}` with 0/1 labels.

## Output
`{"specificity": float, "npv": float}`, each rounded to 4 decimals.

## Example
Input: `{"y_true":[0,0,0,1,1],"y_pred":[0,0,1,1,0]}`
Output: `{"specificity":0.6667,"npv":0.6667}`
