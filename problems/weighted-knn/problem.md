Plain k-NN lets a barely-relevant far neighbour vote as loudly as a near twin. Distance-weighted k-NN fixes that: each of the k nearest training points votes with weight 1/(distance + 1e-9). For every query, take the k nearest by Euclidean distance (ties by smaller training index), sum the weights per label, and predict the label with the largest weighted vote - ties on the vote go to the smallest label.

## Input
Your `solve(payload)` function receives: `{"X_train": [[float]], "y_train": [int], "X_test": [[float]], "k": int}`.

## Output
A JSON list of predicted labels.

## Example
Input: `{"X_train":[[0],[1],[5]],"y_train":[0,0,1],"X_test":[[4.6]],"k":3}`
Output: `[1]`
