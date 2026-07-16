Entropy measures the impurity of a label set and drives ID3/C4.5 decision
tree splits - a pure node has entropy 0, a 50/50 binary node has entropy 1.

Given a list of integer labels, compute the Shannon entropy **in bits**:

```
H = -sum_c p_c * log2(p_c)     where p_c = count(c) / n
```

Classes that do not appear contribute nothing.

## Input
`{"labels": [int]}`

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"labels":[0,0,1,1]}`
Output: `1.0`
