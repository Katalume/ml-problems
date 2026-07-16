The stationary distribution of a Markov chain is where the process spends its
time in the long run - the mathematical core of PageRank, MCMC, and queueing
models.

Given a row-stochastic transition matrix `P` (entry `P[i][j]` = probability
of moving from state `i` to `j`), start from the uniform distribution and
apply

```
pi_new[j] = sum_i pi[i] * P[i][j]
```

for exactly `iterations` rounds (double-buffered).

## Input
`{"P": [[float]], "iterations": int}`

## Output
The distribution as a JSON list, each value rounded to 4 decimals.

## Example
Input: `{"P":[[0.9,0.1],[0.5,0.5]],"iterations":100}`
Output: `[0.8333,0.1667]`
