Accuracy is the most basic classification metric: the fraction of predictions
that exactly match the true label. It works unchanged for any number of
classes, which is why it is always the first number you look at (and the
first number that misleads you on imbalanced data).

Given two equal-length integer label lists, compute the fraction of positions
where they agree.

## Input
`{"y_true": [int], "y_pred": [int]}`

## Output
A single JSON number - the accuracy rounded to 4 decimals.

## Example
Input: `{"y_true":[0,1,2,1],"y_pred":[0,2,2,1]}`
Output: `0.75`
