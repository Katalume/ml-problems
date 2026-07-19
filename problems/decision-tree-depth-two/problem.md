Build a real (if small) decision tree, exactly and deterministically. Grow a binary tree of depth at most 2 on binary labels: at each node, if the node is pure or no valid split exists, it becomes a leaf predicting the majority label (ties -> 0). Otherwise choose the (feature, threshold) minimizing weighted Gini impurity, where thresholds are midpoints between consecutive DISTINCT sorted values of that feature within the node; ties -> smaller feature index, then smaller threshold. Samples with value <= threshold go left. The root splits, its children may each split once more (depth 2), grandchildren are always leaves. Classify each test row.

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "y_train": [int], "X_test": [[float]]}` - 0/1 labels.

## Output
A JSON list of predictions for X_test.

## Example
Input: `{"X_train":[[1,10],[2,10],[3,20],[4,20]],"y_train":[0,0,1,1],"X_test":[[1.5,10],[3.5,20]]}`
Output: `[0,1]`
