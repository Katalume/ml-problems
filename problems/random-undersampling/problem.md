When negatives outnumber positives 100:1, undersampling the majority is the fastest rebalance. Seed random.Random(seed). Find the minority class count m. For EACH class in ascending label order, keep all samples if the class has <= m members; otherwise choose rng.sample(indices, m) where indices are that class's sample indices in dataset order. Return all kept indices sorted ascending.

## Input
Your `solve(payload)` function receives: `{"y": [int], "seed": int}`.

## Output
`{"kept": [int], "per_class": {label: int}}` - kept indices sorted; per-class kept counts (string keys).

## Example
Input: `{"y":[0,0,0,0,1,1],"seed":5}`
Output: `{"kept":[2,3,4,5],"per_class":{"0":2,"1":2}}`
