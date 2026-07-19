Multiclass logistic regression (softmax regression) is the canonical linear classifier for k > 2 classes. With weight matrix W (k x d) and biases b (k), train by full-batch gradient descent from zeros: probabilities p = softmax(Wx + b) (stable: subtract the max logit), gradients grad_W[c] = (1/n) sum (p_c - [y==c]) x and grad_b[c] = (1/n) sum (p_c - [y==c]). After `epochs` steps with rate lr, predict each training point's class (argmax probability, ties -> smaller class).

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [int], "num_classes": int, "lr": float, "epochs": int}`.

## Output
`{"preds": [int], "b": [float]}` - final biases rounded to 4 decimals.

## Example
Input: `{"X":[[0],[1],[2],[3]],"y":[0,0,1,1],"num_classes":2,"lr":0.5,"epochs":300}`
Output: `{"preds":[0,0,1,1],"b":[3.6951,-3.6951]}`
