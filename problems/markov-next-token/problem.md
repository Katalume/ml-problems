Before transformers, language models were counting machines. Train a bigram model on a token list: for each context token, count what follows it. Then for each query context, predict the most frequent successor (ties -> alphabetically smallest); a context never seen in training predicts the overall most frequent token in the corpus (same tie rule).

## Input
Your `solve(payload)` function receives: `{"tokens": [str], "queries": [str]}`.

## Output
A JSON list of predicted next tokens, one per query.

## Example
Input: `{"tokens":["the","cat","sat","the","cat","ran"],"queries":["cat","the","dog"]}`
Output: `["ran","cat","cat"]`
