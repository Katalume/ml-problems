The nearest-centroid classifier compresses each class to its mean vector and assigns queries to the closest class mean - it is scikit-learn's NearestCentroid and the geometric heart of linear discriminant intuition. Compute each class centroid from the training data, then classify each query by Euclidean distance to the centroids; distance ties go to the smaller class label.

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "y_train": [int], "X_test": [[float]]}` - every class appears at least once.

## Output
`{"centroids": {label: [float]}, "preds": [int]}` - centroid coords rounded to 4 decimals (labels as string keys), predictions in query order.

## Example
Input: `{"X_train":[[0,0],[2,0],[10,10]],"y_train":[0,0,1],"X_test":[[1,1],[9,9]]}`
Output: `{"centroids":{"0":[1.0,0.0],"1":[10.0,10.0]},"preds":[0,1]}`
