Transformers replaced batch norm with layer norm: each SAMPLE is normalized across its own features, so the computation is batch-size independent. For each row of X compute its mean and population variance across features, normalize with eps = 1e-5, and apply the shared per-feature affine y = gamma*x_hat + beta. Return the output matrix.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "gamma": [float], "beta": [float]}`.

## Output
The normalized matrix, values rounded to 4 decimals.

## Example
Input: `{"X":[[1,2,3],[10,20,30]],"gamma":[1,1,1],"beta":[0,0,0]}`
Output: `[[-1.2247,0.0,1.2247],[-1.2247,0.0,1.2247]]`
