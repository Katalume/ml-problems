Before you can pick the best split you must score a single node. Given the class labels landing in one decision-tree node, compute its Gini impurity 1 - sum_c p_c^2 and its entropy in bits -sum_c p_c log2(p_c) (empty sums are 0; a pure node scores 0 on both).

## Input
Your `solve(payload)` function receives: `{"labels": [int]}` - non-empty.

## Output
`{"gini": float, "entropy": float}`, each rounded to 4 decimals.

## Example
Input: `{"labels":[0,0,1,1]}`
Output: `{"gini":0.5,"entropy":1.0}`
