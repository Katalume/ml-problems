The simplest anomaly detector still catches a shocking share of real incidents: score every point by how many standard deviations it sits from the mean. Compute each value's |z| using the population standard deviation, and return the indices of the top_k most anomalous points ordered by |z| descending (ties -> smaller index), along with their z-scores (signed, rounded to 4 decimals, in the same order).

## Input
Your `solve(payload)` function receives: `{"values": [float], "top_k": int}` - values not constant.

## Output
`{"indices": [int], "zscores": [float]}`.

## Example
Input: `{"values":[10,11,9,10,50],"top_k":1}`
Output: `{"indices":[4],"zscores":[1.9984]}`
