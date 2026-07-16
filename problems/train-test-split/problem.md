Splitting data into train and test partitions is the first step of nearly every
supervised-learning workflow. Implement the deterministic variant.

Given features `X`, labels `y` and a `test_ratio`, let
`n_test = max(1, floor(len(X) * test_ratio))`. The **last** `n_test` rows form
the test set; everything before them is the training set. Rows keep their
relative order, and `X`/`y` stay aligned.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [int], "test_ratio": float}`

## Output
A JSON object: `{"X_train": ..., "X_test": ..., "y_train": ..., "y_test": ...}`

## Example
Input: `{"X":[[1],[2],[3],[4]],"y":[0,1,0,1],"test_ratio":0.25}`
Output: `{"X_train":[[1],[2],[3]],"X_test":[[4]],"y_train":[0,1,0],"y_test":[1]}`
