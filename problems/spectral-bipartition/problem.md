Spectral clustering cuts a graph along its weakest seam using the Laplacian's second eigenvector (the Fiedler vector). Given a symmetric adjacency matrix A: build L = D - A (D = diagonal degree matrix). Approximate the Fiedler vector with deflated power iteration on M = c*I - L where c = 2*max_degree + 1: start from v0[i] = 1 if i is even else -1; repeat 300 times: v <- Mv, subtract the mean (deflating the constant eigenvector), then normalize to unit length. Partition: nodes with v[i] >= 0 form group 1, the rest group 0. Return the 0/1 labels and the cut size (edges crossing the partition). The tests use graphs with a clearly dominant spectral gap.

## Input
Your `solve(payload)` function receives: `{"A": [[int]]}` - symmetric 0/1 adjacency, no self-loops.

## Output
`{"labels": [int], "cut_edges": int}`.

## Example
Input: `{"A":[[0,1,1,0,0,0],[1,0,1,0,0,0],[1,1,0,1,0,0],[0,0,1,0,1,1],[0,0,0,1,0,1],[0,0,0,1,1,0]]}`
Output: `{"labels":[1,1,1,0,0,0],"cut_edges":1}`
