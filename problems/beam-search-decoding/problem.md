Greedy decoding takes the best token at each step and often paints itself into a corner; beam search keeps the B best partial sequences alive. Given a T x V matrix of per-step token log-probabilities (step-wise independent for this exercise), run beam width B: start with the empty sequence (score 0); at each step extend EVERY beam with EVERY token, adding the token's log-prob; keep the top B by (score descending, sequence lexicographically ascending as a tie-break). Return the best final sequence and its score.

## Input
Your `solve(payload)` function receives: `{"logprobs": [[float]], "beam": int}`.

## Output
`{"tokens": [int], "score": float}` (score rounded to 4 decimals).

## Example
Input: `{"logprobs":[[-0.1,-2.3],[-3.0,-0.2]],"beam":2}`
Output: `{"tokens":[0,1],"score":-0.3}`
