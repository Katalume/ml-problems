Attention is permutation-blind, so transformers inject order through sinusoidal position codes. For positions 0..n_pos-1 and model dimension d_model (even), compute PE[pos][2i] = sin(pos / 10000^(2i/d_model)) and PE[pos][2i+1] = cos(pos / 10000^(2i/d_model)). Return the full n_pos x d_model matrix rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"n_pos": int, "d_model": int}` - d_model is even.

## Output
The encoding matrix as JSON.

## Example
Input: `{"n_pos":2,"d_model":4}`
Output: `[[0.0,1.0,0.0,1.0],[0.8415,0.5403,0.01,1.0]]`
