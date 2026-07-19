BM25 is the ranking function behind Elasticsearch and Lucene - tf-idf's battle-hardened successor with saturation and length normalization. Tokenize docs and query (lowercase, split on non-alphanumerics). With k1 = 1.5, b = 0.75, N docs, avgdl the mean doc token count, df(t) the count of docs containing t, and idf(t) = ln((N - df + 0.5)/(df + 0.5) + 1): score(doc) = sum over UNIQUE query terms of idf * tf*(k1+1) / (tf + k1*(1 - b + b*len/avgdl)). Rank docs by score descending, ties -> smaller index.

## Input
Your `solve(payload)` function receives: `{"docs": [str], "query": str}`.

## Output
`{"ranking": [int], "scores": [float]}` - scores in input-doc order, rounded to 4 decimals.

## Example
Input: `{"docs":["the cat sat","cat cat cat cat","dogs bark"],"query":"cat"}`
Output: `{"ranking":[1,0,2],"scores":[0.47,0.8,0.0]}`
