The hinge loss is what SVMs actually optimise: it demands not just the right side of the boundary but a MARGIN. For labels in {-1, +1} and raw decision scores s, each sample's hinge loss is max(0, 1 - y*s) and its squared hinge is that value squared. Return the mean of each and the count of margin violations (samples with y*s < 1).

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "scores": [float]}` - labels are -1 or +1.

## Output
`{"hinge": float, "squared_hinge": float, "violations": int}` (means rounded to 4 decimals).

## Example
Input: `{"y_true":[1,-1,1],"scores":[2.0,-0.5,0.3]}`
Output: `{"hinge":0.4,"squared_hinge":0.2467,"violations":2}`
