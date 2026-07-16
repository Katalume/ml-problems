Multinomial Naive Bayes is the classic spam filter: word counts, Laplace
smoothing, log arithmetic - and shockingly hard to beat on short text.

**Tokenize** by lowercasing and splitting on runs of non-alphanumerics. The
vocabulary `V` is the set of all distinct training tokens.

**Fit**: `prior_c` = fraction of documents with class `c`; `count(t, c)` =
occurrences of token `t` in class-`c` documents; `total_c` = all tokens in
class `c`.

**Predict** for each test document (tokens **not** in `V` are skipped):

```
score(c) = ln(prior_c) + sum_tokens ln( (count(t, c) + 1) / (total_c + |V|) )
```

Return the argmax class; ties -> smallest class index.

## Input
`{"train_docs": [str], "train_labels": [int], "test_docs": [str]}`

## Output
A JSON list of predicted class indices.

## Example
Input: `{"train_docs":["buy cheap pills","meeting at noon"],"train_labels":[1,0],"test_docs":["cheap pills now"]}`
Output: `[1]`
