k-NN regression predicts a number instead of a class: the average target of
the `k` closest training points.

For each query point, find the `k` nearest training points by Euclidean
distance (ties broken by smaller training index) and predict the **mean** of
their targets.

## Input
`{"X_train": [[float]], "y_train": [float], "X_test": [[float]], "k": int}`

## Output
A JSON list of predictions, each rounded to 4 decimals.

## Example
Input: `{"X_train":[[0],[1],[2],[10]],"y_train":[0,1,2,10],"X_test":[[1.4]],"k":3}`
Output: `[1.0]` - neighbours are 1, 2, 0 with targets 1, 2, 0.
