The silhouette score judges a clustering without ground truth: +1 means tight,
well-separated clusters; 0 means overlapping; negative means points sit in
the wrong cluster.

For each point `i` with cluster `C`:

- `a(i)` = mean distance from `i` to the other points of `C` (itself excluded)
- `b(i)` = the minimum over other clusters `C'` of the mean distance from `i`
  to all points of `C'`
- `s(i) = (b - a) / max(a, b)`

Report the mean of `s(i)` over all points, rounded to 4 decimals. Every
cluster in the input has at least 2 points.

## Input
`{"X": [[float]], "labels": [int]}`

## Output
A single JSON number.

## Example
Input: `{"X":[[0,0],[0,1],[10,10],[10,11]],"labels":[0,0,1,1]}`
Output: `0.9291`
