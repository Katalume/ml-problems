MAP@K is the recommender-system metric that rewards putting relevant items EARLY. For one user: walk the top-K ranked items; at each position i (1-based) holding a relevant item, add precision@i (relevant seen so far / i); divide the sum by min(K, number of relevant items). Average this over all users; a user with no relevant items contributes 0.

## Input
Your `solve(payload)` function receives: `{"rankings": [[int]], "relevant": [[int]], "k": int}` - parallel per-user lists.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"rankings":[[1,2,3],[9,8,7]],"relevant":[[1,3],[7]],"k":3}`
Output: `0.5833`
