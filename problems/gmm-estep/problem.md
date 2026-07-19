The E-step of EM computes each point's soft membership. For a two-component 1-D Gaussian mixture with given means, variances and weights, compute for every x the responsibility of component 1: r = w1*N(x|mu1,var1) / (w0*N(x|mu0,var0) + w1*N(x|mu1,var1)), where N is the Gaussian density. Return the responsibilities rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"x": [float], "mu": [float], "var": [float], "weights": [float]}` - two components.

## Output
A JSON list of component-1 responsibilities.

## Example
Input: `{"x":[0,5],"mu":[0,5],"var":[1,1],"weights":[0.5,0.5]}`
Output: `[0.0,1.0]`
