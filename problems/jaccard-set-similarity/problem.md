Jaccard similarity - intersection over union of two sets - drives near-duplicate detection, tag matching and recommendation overlap scores. Given two lists of strings, treat each as a set and compute |A intersect B| / |A union B|; two empty sets are defined as similarity 1.0.

## Input
Your `solve(payload)` function receives: `{"a": [str], "b": [str]}`.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"a":["ml","ai","data"],"b":["ai","data","code"]}`
Output: `0.5`
