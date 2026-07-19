MCC is the single binary-classification number statisticians trust most: it only rewards predictions correlated with reality, and no amount of class imbalance can inflate it. From TP, TN, FP, FN compute MCC = (TP*TN - FP*FN) / sqrt((TP+FP)(TP+FN)(TN+FP)(TN+FN)); when any factor in the denominator is 0, define MCC = 0.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int]}` - 0/1 labels.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"y_true":[1,1,0,0],"y_pred":[1,0,0,0]}`
Output: `0.5774`
