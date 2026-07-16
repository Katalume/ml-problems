Build the heart of a search engine: rank documents against a query with
tf-idf and cosine similarity.

**Tokenization:** lowercase the text, then split on every run of
non-alphanumeric characters (`[^a-z0-9]+`). Empty tokens are discarded.

**Weights** (computed from the documents only, `N` = number of documents,
`df(t)` = documents containing `t`):

```
tf(t, d)  = raw count of t in d
idf(t)    = ln((1 + N) / (1 + df(t))) + 1
w(t, d)   = tf(t, d) * idf(t)
```

L2-normalize every document vector. The query is embedded the same way using
the **document** idf table (query terms unseen in the corpus get idf from the
formula with df = 0 but contribute nothing to similarity anyway), then
L2-normalized too.

**Score** = dot product of normalized vectors. Rank all documents by score
descending; round scores to 6 decimals before comparing and break ties by the
smaller document index. Documents (or a query) with no tokens score 0.

## Input
`{"docs": [str], "query": str}`

## Output
`{"ranking": [int], "scores": [float]}` - `ranking` is every document index
sorted best-first; `scores[i]` is the score of document `i` (input order),
rounded to 4 decimals.

## Example
Input: `{"docs":["the cat sat","the dog ran","cats and dogs"],"query":"cat"}`
Output: document 0 ranks first - it is the only one containing the exact token `cat`.
