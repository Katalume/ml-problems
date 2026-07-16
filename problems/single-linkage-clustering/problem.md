Hierarchical clustering builds structure bottom-up: every point starts as its
own cluster and the two closest clusters merge repeatedly. Implement the
**single-linkage** variant, where the distance between clusters is the
minimum Euclidean distance between any member of one and any member of the
other.

Start with `n` singleton clusters. While more than `k` clusters remain, merge
the pair with the smallest linkage distance. **Tie-breaking:** among pairs
with equal distance, pick the pair whose smaller lowest-member-index is
smallest; if still tied, the one whose other cluster has the smallest
lowest member index.

Finally, sort the `k` surviving clusters by their smallest member index and
label them 0..k-1 in that order.

## Input
`{"X": [[float]], "k": int}`

## Output
A JSON list - the cluster label of every input point, in input order.

## Example
Input: `{"X":[[0,0],[0,1],[10,10],[10,11],[5,5]],"k":3}`
Output: `[0,0,1,1,2]` (clusters renumbered by smallest member).
