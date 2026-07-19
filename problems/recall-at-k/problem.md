Recall@K answers the complement of precision@K: of everything the user actually wanted, how much made the top-K list? For each user compute |top-K intersect relevant| / |relevant| (users with an empty relevant set contribute 0 and still count in the average), then return both the per-user values and their mean.

## Input
Your `solve(payload)` function receives: `{"rankings": [[int]], "relevant": [[int]], "k": int}`.

## Output
`{"per_user": [float], "mean": float}` - all rounded to 4 decimals.

## Example
Input: `{"rankings":[[1,2,3,4],[9,8]],"relevant":[[2,4,6],[1]],"k":3}`
Output: `{"per_user":[0.3333,0.0],"mean":0.1666}`
