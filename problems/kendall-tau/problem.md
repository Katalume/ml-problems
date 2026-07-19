Kendall's tau counts pairwise agreements: for every pair of items, do the two lists order them the same way? Compute tau-a = (concordant - discordant) / (n(n-1)/2) over all pairs (i, j) with i < j. A pair is concordant when (x_i - x_j) and (y_i - y_j) have the same nonzero sign, discordant when opposite; pairs tied in either list count as neither. The inputs contain no ties.

## Input
Your `solve(payload)` function receives: `{"x": [float], "y": [float]}` - no tied values within either list.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"x":[1,2,3],"y":[3,2,1]}`
Output: `-1.0`
