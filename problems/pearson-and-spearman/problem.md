Pearson measures linear association; Spearman measures monotonic association by running Pearson on ranks - together they reveal whether a relationship is linear, merely monotonic, or neither. Compute both for two equal-length lists. Rank with average ranks for ties (rank positions are 1-based; tied values share the mean of their positions). Neither list is constant.

## Input
Your `solve(payload)` function receives: `{"x": [float], "y": [float]}`.

## Output
`{"pearson": float, "spearman": float}`, each rounded to 4 decimals.

## Example
Input: `{"x":[1,2,3,4,5],"y":[1,4,9,16,25]}`
Output: `{"pearson":0.9811,"spearman":1.0}`
