Imbalanced datasets need reweighting or the majority class swamps the loss.
Compute scikit-learn's `class_weight="balanced"` formula.

For each class `c` that appears in the labels:

```
weight_c = n / (k * count_c)
```

where `n` is the total sample count and `k` is the number of **distinct
observed classes**.

## Input
`{"labels": [int]}`

## Output
A JSON object mapping each observed class (as a string key, since JSON keys
are strings) to its weight rounded to 4 decimals, keys in ascending numeric
order.

## Example
Input: `{"labels":[0,0,0,1]}`
Output: `{"0":0.6667,"1":2.0}`
