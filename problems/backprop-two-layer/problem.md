Derive and implement one full backward pass - the computation autograd hides from you. Network: hidden h = sigmoid(W1 x + b1) (W1 is h_dim x d), output yhat = W2 h + b2 (scalar; W2 is a vector), loss L = mean over the batch of (yhat - y)^2. Compute the batch-averaged gradients of L with respect to W2, b2, W1, b1 at the GIVEN parameters: per sample, dyhat = 2(yhat - y); dW2 = dyhat*h; db2 = dyhat; dh = dyhat*W2; dz1 = dh*h*(1-h); dW1 = outer(dz1, x); db1 = dz1. Average each gradient over the batch and round to 6 decimals.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [float], "W1": [[float]], "b1": [float], "W2": [float], "b2": float}`.

## Output
`{"dW2": [float], "db2": float, "dW1": [[float]], "db1": [float]}`.

## Example
Input: `{"X":[[1,0]],"y":[1.0],"W1":[[0.5,0.1],[-0.3,0.2]],"b1":[0,0],"W2":[0.4,-0.2],"b2":0.1}`
Output: `{"dW2":[-0.916419,-0.626529],"db2":-1.472256,"dW1":[[-0.138394,0.0],[0.071981,0.0]],"db1":[-0.138394,0.071981]}`
