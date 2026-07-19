High-cardinality categorical columns explode one-hot width; the standard remedy folds infrequent levels into a single OTHER bucket. Replace every category whose count is strictly below min_count with the string "OTHER", keeping everything else and preserving order.

## Input
Your `solve(payload)` function receives: `{"values": [str], "min_count": int}`.

## Output
`{"values": [str], "grouped": [str]}` - transformed list plus the sorted distinct categories that were folded.

## Example
Input: `{"values":["a","b","a","c","a","b"],"min_count":2}`
Output: `{"values":["a","b","a","OTHER","a","b"],"grouped":["c"]}`
