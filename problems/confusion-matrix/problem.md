The confusion matrix is the foundation of nearly every classification metric -
precision, recall, and F1 all read directly from it.

Given true labels, predicted labels and the number of classes `k`, build the
`k x k` matrix `M` where `M[i][j]` counts samples whose **true class is `i`**
and **predicted class is `j`**. Classes that never appear still get their row
and column of zeros.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int], "num_classes": int}`

## Output
The matrix as a JSON list of lists of integers.

## Example
Input: `{"y_true":[0,1,1],"y_pred":[0,0,1],"num_classes":2}`
Output: `[[1,0],[1,1]]` - one true-0 predicted 0; the true-1s split between 0 and 1.
