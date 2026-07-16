K-means assigns each point to one cluster; a Gaussian mixture lets points
belong fractionally, fit by Expectation-Maximization - the algorithm behind
soft clustering, speaker ID, and density estimation.

One-dimensional, two components. From the given `mu = [mu0, mu1]`,
`var = [var0, var1]`, `pi = [pi0, pi1]`, repeat `iterations` times:

**E-step** - for each `x_i`, with
`N(x|m,v) = exp(-(x-m)^2 / (2v)) / sqrt(2*pi_const*v)`:

```
r_i = pi1 * N(x_i|mu1,var1) / ( pi0 * N(x_i|mu0,var0) + pi1 * N(x_i|mu1,var1) )
```

**M-step** (component 0 uses weights `1 - r_i`, component 1 uses `r_i`):

```
n_k   = sum of weights          pi_k = n_k / n
mu_k  = weighted mean of x
var_k = max( weighted mean of (x - NEW mu_k)^2 , 1e-6 )
```

## Input
`{"x": [float], "mu": [float], "var": [float], "pi": [float], "iterations": int}`

## Output
`{"mu": [float], "var": [float], "pi": [float]}` - all rounded to 4 decimals.

## Example
Input: `{"x":[0,0.5,10,10.5],"mu":[0,10],"var":[1,1],"pi":[0.5,0.5],"iterations":20}`
Output: `{"mu":[0.25,10.25],"var":[0.0625,0.0625],"pi":[0.5,0.5]}`
