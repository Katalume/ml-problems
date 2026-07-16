PageRank - the algorithm that started Google - scores nodes by the rank of
whoever links to them. Implement the damped power iteration.

Graph: `links[i]` lists the pages that page `i` links to. Start from
`r = [1/n] * n`. Each of `iterations` rounds computes a **new** vector:

```
new_r[j] = (1 - d)/n + d * ( sum over i linking to j of r[i]/outdeg(i)
                             + sum over dangling i of r[i]/n )
```

where dangling pages (no out-links) donate their rank to everyone equally.
Use double buffering - the whole round reads the old vector.

## Input
`{"links": [[int]], "damping": float, "iterations": int}`

## Output
The rank vector as a JSON list, each value rounded to 4 decimals.

## Example
Input: `{"links":[[1],[0],[0]],"damping":0.85,"iterations":50}`
Output: node 0 collects the most rank; ranks sum to 1 (within rounding).
