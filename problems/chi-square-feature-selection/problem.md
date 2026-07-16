Before embeddings, text classifiers were built on chi-square-selected n-grams;
the technique still rules tabular pipelines with thousands of sparse features.

For each binary feature `f`, with `present = sum_i X[i][f]` and class counts
`n_c`:

```
observed_c = count of samples with class c AND feature 1
expected_c = present * n_c / n
chi2(f)    = sum over classes with expected_c > 0 of (observed_c - expected_c)^2 / expected_c
```

(this is exactly scikit-learn's `chi2` for binary features). Rank features by
score **descending** (ties -> smaller index) and return the top `k`.

## Input
`{"X": [[int]], "y": [int], "top_k": int}` - X entries are 0/1.

## Output
`{"selected": [int], "scores": [float]}` - the chosen feature indices in rank
order and their scores rounded to 4 decimals.

## Example
Input: `{"X":[[1,0],[1,0],[0,1],[0,1]],"y":[1,1,0,0],"top_k":1}`
Output: `{"selected":[0],"scores":[2.0]}` (feature 1 also scores 2.0; the tie goes to index 0).
