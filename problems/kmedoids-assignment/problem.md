K-medoids anchors clusters on real data points, making it robust to outliers and usable with any distance. Given the dataset and the indices of the current medoids, assign every point to its nearest medoid by Euclidean distance (ties -> the medoid appearing earlier in the medoid list) and compute the total cost (sum of distances, NOT squared). Also report each medoid's cluster size.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "medoids": [int]}`.

## Output
`{"labels": [int], "cost": float, "sizes": [int]}` - labels index into the medoid list; cost rounded to 4 decimals.

## Example
Input: `{"X":[[0],[1],[9],[10]],"medoids":[0,3]}`
Output: `{"labels":[0,0,1,1],"cost":2.0,"sizes":[2,2]}`
