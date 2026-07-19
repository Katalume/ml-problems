Marketing and fraud teams ask one question of a model: if I act on the top k scores, how much better than random am I? Sort by score descending (ties by smaller index), take the top k, and compute lift@k = (precision within top k) / (base rate of positives in the whole set). The base rate is never zero in the tests.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "scores": [float], "k": int}`.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"y_true":[1,0,1,0,0,0],"scores":[0.9,0.8,0.7,0.4,0.3,0.2],"k":2}`
Output: `1.5`
