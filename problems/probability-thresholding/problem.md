A classifier outputs probabilities; a decision needs labels. The threshold you
choose trades precision against recall.

Given probabilities and a threshold `t`, label each sample `1` when
`p >= t`, else `0`, and also report how many positives that produces.

## Input
`{"probs": [float], "threshold": float}`

## Output
`{"labels": [int], "positives": int}`

## Example
Input: `{"probs":[0.2,0.5,0.9],"threshold":0.5}`
Output: `{"labels":[0,1,1],"positives":2}`
