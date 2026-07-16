Implement Lloyd's k-means algorithm with fully deterministic behaviour.

You are given the data, the **initial centroids**, and an iteration count.
Each iteration:

1. **Assign** every point to its nearest centroid by Euclidean distance.
   If two centroids are equally near, choose the one with the lower index.
2. **Update** every centroid to the mean of its assigned points. A centroid
   with no assigned points stays exactly where it is.

After the final iteration, recompute the assignment once more (step 1) so the
labels match the final centroids.

## Input
`{"X": [[float]], "initial_centroids": [[float]], "iterations": int}`

## Output
`{"centroids": [[float]], "labels": [int]}` - centroid coordinates rounded to
4 decimals, labels are centroid indices for each input point in order.

## Example
Input: `{"X":[[0,0],[0,1],[10,10],[10,11]],"initial_centroids":[[0,0],[10,10]],"iterations":5}`
Output: `{"centroids":[[0.0,0.5],[10.0,10.5]],"labels":[0,0,1,1]}`
