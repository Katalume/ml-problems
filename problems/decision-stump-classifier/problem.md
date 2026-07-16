A decision stump is a one-split tree - weak alone, but the standard weak
learner inside AdaBoost. Train one by direct search.

For every feature `f` and every candidate threshold (midpoints between
consecutive **distinct** sorted values of that feature), split the training
data into `value <= t` (left) and `value > t` (right). Each leaf predicts its
**majority** training label (tie -> label 0). The stump's error is the number
of misclassified training samples.

Choose the stump minimizing error; ties -> smaller feature index, then
smaller threshold. Output predictions for the test set plus the chosen
`feature`, `threshold` (4 decimals) and leaf labels.

## Input
`{"X_train": [[float]], "y_train": [int], "X_test": [[float]]}` - labels 0/1.

## Output
`{"feature": int, "threshold": float, "left": int, "right": int, "preds": [int]}`

## Example
Input: `{"X_train":[[1],[2],[3],[4]],"y_train":[0,0,1,1],"X_test":[[1.5],[3.7]]}`
Output: `{"feature":0,"threshold":2.5,"left":0,"right":1,"preds":[0,1]}`
