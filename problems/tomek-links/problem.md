A Tomek link is a pair of opposite-class points that are each other's single nearest neighbour - the tell-tale signature of class overlap and boundary noise. For every point compute its nearest neighbour (Euclidean; ties -> smaller index). Return all pairs [i, j] with i < j where i and j are mutual nearest neighbours AND have different labels, sorted by i then j.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [int]}`.

## Output
A JSON list of [i, j] pairs (possibly empty).

## Example
Input: `{"X":[[0],[0.5],[10]],"y":[0,1,1]}`
Output: `[[0,1]]`
