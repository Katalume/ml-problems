Implement a k-nearest-neighbours classifier from scratch.

Given a training set of numeric feature vectors with integer class labels and a
list of query points, predict the label of each query point: find its `k`
nearest training points by Euclidean distance and return their most common
label.

Deterministic rules:

- Distance ties are resolved by training-set order (earlier point wins).
- Vote ties are resolved by choosing the **smallest** label.

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "y_train": [int], "X_test": [[float]], "k": int}`

## Output
A JSON list with one predicted integer label per test point.

## Example
Input: `{"X_train":[[5.1,3.5],[6.5,3.0]],"y_train":[0,1],"X_test":[[5.0,3.4]],"k":1}`
Output: `[0]` - the query is closest to the first training point, labelled 0.
