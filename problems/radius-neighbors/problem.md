Instead of a fixed k, radius-neighbours classification votes among ALL training points within distance r - denser regions get more voters. For each query, collect training points with Euclidean distance <= r and predict their majority label (ties -> smallest label). A query with no neighbours inside r falls back to the global majority label of the training set (same tie rule).

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "y_train": [int], "X_test": [[float]], "radius": float}`.

## Output
A JSON list of predicted labels.

## Example
Input: `{"X_train":[[0],[0.5],[9]],"y_train":[0,0,1],"X_test":[[0.2],[20]],"radius":1.0}`
Output: `[0,0]`
