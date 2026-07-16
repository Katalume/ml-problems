A plain split can starve a rare class out of the test set entirely -
stratification splits **each class separately** so proportions survive.

For each class (processed in ascending class order): collect its sample
indices in dataset order, compute `n_test = max(1, floor(count * test_ratio))`,
and send the **last** `n_test` of those indices to the test set, the rest to
train. Finally output both index lists sorted ascending.

## Input
`{"y": [int], "test_ratio": float}`

## Output
`{"train_idx": [int], "test_idx": [int]}`

## Example
Input: `{"y":[0,1,0,1,0,1],"test_ratio":0.34}`
Output: `{"train_idx":[0,1,2,3],"test_idx":[4,5]}`
