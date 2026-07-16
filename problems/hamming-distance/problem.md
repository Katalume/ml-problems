Hamming distance counts positions where two equal-length sequences disagree -
used for binary codes, categorical feature comparison, and near-duplicate
detection with hashes.

Given two equal-length integer sequences, report both the raw mismatch count
and the normalized distance (count / length).

## Input
`{"a": [int], "b": [int]}`

## Output
`{"distance": int, "normalized": float}` - normalized rounded to 4 decimals.

## Example
Input: `{"a":[1,0,1,1],"b":[1,1,1,0]}`
Output: `{"distance":2,"normalized":0.5}`
