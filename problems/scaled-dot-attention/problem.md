This is THE transformer equation. Given query, key and value matrices (rows are positions), compute Attention(Q, K, V) = softmax(Q K^T / sqrt(d_k)) V, where d_k is the key dimension and the softmax (stable: subtract the row max) is applied to each row of the score matrix. Return both the attention-weight matrix and the output.

## Input
Your `solve(payload)` function receives: `{"Q": [[float]], "K": [[float]], "V": [[float]]}` - K and V have equal row counts.

## Output
`{"weights": [[float]], "output": [[float]]}` - both rounded to 4 decimals.

## Example
Input: `{"Q":[[1,0]],"K":[[1,0],[0,1]],"V":[[10,0],[0,10]]}`
Output: `{"weights":[[0.6698,0.3302]],"output":[[6.6976,3.3024]]}`
