Serious model development needs THREE partitions: train to fit, validation to tune, test to report. Given n samples and two ratios, let n_test = max(1, floor(n*test_ratio)) and n_val = max(1, floor(n*val_ratio)). The LAST n_test indices are test, the n_val before them validation, the rest training - all in original order.

## Input
Your `solve(payload)` function receives: `{"n": int, "val_ratio": float, "test_ratio": float}` (always leaves at least 1 training sample).

## Output
`{"train": [int], "val": [int], "test": [int]}` - index lists.

## Example
Input: `{"n":10,"val_ratio":0.2,"test_ratio":0.2}`
Output: `{"train":[0,1,2,3,4,5],"val":[6,7],"test":[8,9]}`
