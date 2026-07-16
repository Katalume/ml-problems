Recommender systems live and die by their top of the list. Precision@K asks:
of the first `K` items we showed each user, how many were actually relevant?

For each user `u` with ranked recommendations `R_u` and relevant set `S_u`:

```
P@K(u) = |top-K of R_u  intersect  S_u| / K
```

Note the denominator is always `K` (the standard definition), even when the
user has fewer than `K` relevant items. Report each user's `P@K` and the mean
over users.

## Input
`{"rankings": [[int]], "relevant": [[int]], "k": int}` - parallel per-user lists.

## Output
`{"per_user": [float], "mean": float}` - all values rounded to 4 decimals.

## Example
Input: `{"rankings":[[1,2,3,4],[9,8,7]],"relevant":[[2,4],[7]],"k":2}`
Output: `{"per_user":[0.5,0.0],"mean":0.25}`
