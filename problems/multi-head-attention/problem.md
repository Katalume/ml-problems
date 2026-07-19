Multi-head attention runs several attention functions in parallel and mixes their answers. You are given, for each head h, ready-made Q_h, K_h, V_h matrices, plus a final projection W_o. Per head compute softmax(Q_h K_h^T / sqrt(d_k)) V_h (stable row softmax; d_k is the per-head key width). Concatenate the head outputs along the feature axis in head order, then multiply by W_o (shape: concat_width x d_out). Return the final matrix rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"heads": [{"Q": [[float]], "K": [[float]], "V": [[float]]}], "Wo": [[float]]}`.

## Output
The output matrix as JSON.

## Example
Input: `{"heads":[{"Q":[[1,0]],"K":[[1,0],[0,1]],"V":[[1,0],[0,1]]},{"Q":[[0,1]],"K":[[1,0],[0,1]],"V":[[2,0],[0,2]]}],"Wo":[[1,0],[0,1],[1,0],[0,1]]}`
Output: `[[1.3302,1.6698]]`
