The elbow method plots within-cluster SSE against k and looks for the bend. Given the data and SEVERAL candidate clusterings (one centroid list per candidate k), compute for each candidate the total SSE: every point contributes its SQUARED Euclidean distance to its nearest centroid (ties by smaller centroid index do not affect the value).

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "candidates": [[[float]]]}` - candidates[i] is a centroid list.

## Output
A JSON list with one SSE per candidate, rounded to 4 decimals.

## Example
Input: `{"X":[[0,0],[1,0],[10,10]],"candidates":[[[0.5,0],[10,10]],[[3,3]]]}`
Output: `[0.5,129.0]`
