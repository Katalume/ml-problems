Where single linkage chains through nearest members, complete linkage merges the two clusters whose FARTHEST members are closest - producing compact, roughly spherical clusters. Start from singletons and repeatedly merge the pair minimizing the maximum pairwise distance between members, until k clusters remain. Ties: smaller (lowest-member, other-lowest-member) pair. Renumber final clusters 0..k-1 by their smallest member index.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "k": int}`.

## Output
A JSON list of cluster labels, one per point in input order.

## Example
Input: `{"X":[[0],[1],[10],[11],[5]],"k":2}`
Output: `[0,0,1,1,0]`
