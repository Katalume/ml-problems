Batch normalization standardizes each feature over the batch, then re-scales with learned parameters - the trick that made very deep networks trainable. For a batch matrix X (rows = samples), compute per-feature batch mean and POPULATION variance, normalize x_hat = (x - mean)/sqrt(var + eps) with eps = 1e-5, and output y = gamma*x_hat + beta per feature. Also return the per-feature means and variances.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "gamma": [float], "beta": [float]}`.

## Output
`{"out": [[float]], "mean": [float], "var": [float]}` - all rounded to 4 decimals.

## Example
Input: `{"X":[[1,10],[3,20],[5,30]],"gamma":[1,2],"beta":[0,1]}`
Output: `{"out":[[-1.2247,-1.4495],[0.0,1.0],[1.2247,3.4495]],"mean":[3.0,20.0],"var":[2.6667,66.6667]}`
