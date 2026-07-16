DBSCAN finds arbitrarily-shaped clusters and labels sparse points as noise -
no k needed. Implement it deterministically.

Definitions: the neighbourhood of `p` is every point within distance
`<= eps` (Euclidean), **including `p` itself**; `p` is a **core** point when
its neighbourhood has at least `min_pts` points.

Algorithm: scan points in index order. An unvisited core point starts a new
cluster (ids 0, 1, 2, ... in creation order) and seeds a FIFO queue with
itself. Pop from the queue; assign the popped point's unassigned neighbours
(iterated in index order) to the cluster, and push each newly assigned
neighbour **only if it is core**. Points assigned to no cluster are noise:
label `-1`.

## Input
`{"X": [[float]], "eps": float, "min_pts": int}`

## Output
A JSON list of integer labels (cluster id or -1), one per point.

## Example
Input: `{"X":[[0],[0.5],[1],[10]],"eps":0.6,"min_pts":2}`
Output: `[0,0,0,-1]`
