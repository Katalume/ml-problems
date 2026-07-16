K-means lives or dies by initialization. Farthest-first traversal spreads the
initial centres as far apart as possible - deterministic, and a provable
2-approximation for the k-center problem.

Start with `centres = [start_index]`. Repeat until you have `k` centres: for
every point compute its distance to the **nearest** chosen centre, then add
the point with the **largest** such distance (ties -> smallest point index).

## Input
`{"X": [[float]], "k": int, "start_index": int}`

## Output
A JSON list of the k chosen point indices, in selection order.

## Example
Input: `{"X":[[0],[1],[9],[10]],"k":3,"start_index":0}`
Output: `[0,3,2]` - point 3 (value 10) is farthest from 0; then point 2.
