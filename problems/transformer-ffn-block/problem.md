Half of every transformer layer is the position-wise feed-forward block: expand, activate, contract, add the residual, normalize. For each input row x compute h = relu(x W1 + b1), f = h W2 + b2, r = x + f (residual; W2's output width equals x's width), then LayerNorm(r) with population variance, eps = 1e-5 and the given gamma/beta. Return the block output rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "W1": [[float]], "b1": [float], "W2": [[float]], "b2": [float], "gamma": [float], "beta": [float]}`.

## Output
The output matrix as JSON.

## Example
Input: `{"X":[[1,2]],"W1":[[1,0,1],[0,1,1]],"b1":[0,0,0],"W2":[[1,0],[0,1],[1,1]],"b2":[0,0],"gamma":[1,1],"beta":[0,0]}`
Output: `[[-1.0,1.0]]`
