NDCG is how search and recommendation rankers are actually scored: gains for
relevant items, discounted by how far down the list they appear, normalized
by the best possible ordering.

Given graded relevances in **ranked order** (position 1 first), compute

```
DCG@k  = sum_{i=1..k} (2^rel_i - 1) / log2(i + 1)
IDCG@k = the same over the relevances sorted descending
NDCG@k = DCG@k / IDCG@k
```

## Input
`{"relevances": [int], "k": int}`

## Output
`{"dcg": float, "idcg": float, "ndcg": float}` - all rounded to 4 decimals.

## Example
Input: `{"relevances":[3,2,3,0,1,2],"k":6}`
Output: `{"dcg":13.8478,"idcg":14.5951,"ndcg":0.9488}`
