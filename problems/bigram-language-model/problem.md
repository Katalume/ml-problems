Before transformers there were n-gram models - and they still teach the core
idea: language modelling is next-token probability estimation.

**Training**: tokenize each corpus sentence (lowercase, split on whitespace),
pad it as `<s> w1 ... wn </s>`, and count all unigrams and bigrams. Let `V` =
number of distinct tokens in the **padded** corpus (so `<s>` and `</s>`
count).

**Scoring**: pad the query the same way and compute

```
log P = sum over bigrams (a, b) of ln( (count(a, b) + 1) / (count(a) + V) )
```

## Input
`{"corpus": [str], "query": str}` - every query token appears in the corpus.

## Output
A single JSON number - the log probability rounded to 4 decimals.

## Example
Input: `{"corpus":["the cat sat","the cat ran"],"query":"the cat sat"}`
Output: `-3.8712`
