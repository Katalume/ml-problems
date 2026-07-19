In fraud and medicine, errors have prices: a missed fraud costs far more than a false alarm. Given true labels, predictions and a 2x2 cost matrix C where C[i][j] is the cost of predicting j when the truth is i, compute the total cost, the average cost per sample, and which single cell of the confusion matrix contributed the most total cost (as [i, j]; ties -> smallest i then j).

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int], "costs": [[float]]}` - 0/1 labels.

## Output
`{"total": float, "average": float, "worst_cell": [int, int]}` (numbers rounded to 4 decimals).

## Example
Input: `{"y_true":[1,1,0,0],"y_pred":[0,1,0,1],"costs":[[0,1],[10,0]]}`
Output: `{"total":11.0,"average":2.75,"worst_cell":[1,0]}`
