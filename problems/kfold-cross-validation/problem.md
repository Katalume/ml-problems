Cross-validation is the standard defence against a lucky train/test split.
Generate the fold indices exactly the way scikit-learn's `KFold` does
(without shuffling).

Split indices `0..n-1` into `k` **contiguous** folds in order. Fold sizes:
`floor(n/k)`, with the **first** `n mod k` folds receiving one extra index.
For each fold `i`, the test set is that fold and the train set is every other
index (ascending).

## Input
`{"n": int, "k": int}`

## Output
A JSON list of `k` objects `{"train": [int], "test": [int]}` in fold order.

## Example
Input: `{"n":5,"k":2}`
Output: `[{"train":[3,4],"test":[0,1,2]},{"train":[0,1,2],"test":[3,4]}]`
