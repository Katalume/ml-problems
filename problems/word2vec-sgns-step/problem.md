Word2vec's skip-gram with negative sampling learns embeddings from tiny logistic problems. Given a center-word vector w, a positive context vector c_pos, and a list of negative context vectors, perform ONE SGNS update with rate lr: for the positive pair, g = sigmoid(dot(w, c_pos)) - 1; for each negative, g = sigmoid(dot(w, c_neg)). Accumulate w's total gradient (sum of g*context over all pairs) BEFORE updating anything, update each context vector with its own g*w, then update w. All updates subtract lr*gradient. Return the updated vectors rounded to 6 decimals.

## Input
Your `solve(payload)` function receives: `{"w": [float], "pos": [float], "negs": [[float]], "lr": float}`.

## Output
`{"w": [float], "pos": [float], "negs": [[float]]}`.

## Example
Input: `{"w":[0.1,0.2],"pos":[0.3,-0.1],"negs":[[-0.2,0.4]],"lr":0.1}`
Output: `{"w":[0.125225,0.174425],"pos":[0.304975,-0.09005],"negs":[[-0.20515,0.3897]]}`
