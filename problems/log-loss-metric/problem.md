Log loss is what logistic regression actually minimises and what calibrated probabilities are judged by. Given true 0/1 labels and predicted probabilities, compute -mean(y*ln(p) + (1-y)*ln(1-p)), clipping every probability into [1e-15, 1-1e-15] first so certainty about a wrong answer is punished hard but finitely.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "probs": [float]}`.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"y_true":[1,0,1],"probs":[0.9,0.1,0.8]}`
Output: `0.1446`
