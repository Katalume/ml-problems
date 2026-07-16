The Viterbi algorithm finds the single most likely hidden-state path of a
hidden Markov model - the backbone of classic speech recognition and
part-of-speech tagging.

Given `S` states with start probabilities, an `S x S` transition matrix, an
`S x M` emission matrix, and an observation sequence, compute the most likely
state path. Work in **log space** (zero probability = -infinity):

```
dp[0][s] = ln(start[s]) + ln(emit[s][obs[0]])
dp[t][s] = max_p ( dp[t-1][p] + ln(trans[p][s]) ) + ln(emit[s][obs[t]])
```

Record the argmax `p` as a backpointer. **Ties:** when several previous
states give the same score, keep the smallest index (iterate in increasing
order with a strict `>` comparison). The final path starts from the best last
state (smallest index on ties) and follows the pointers back.

## Input
`{"start": [float], "trans": [[float]], "emit": [[float]], "obs": [int]}`

## Output
A JSON list of state indices - the most likely path, one state per observation.

## Example
Input: `{"start":[0.6,0.4],"trans":[[0.7,0.3],[0.4,0.6]],"emit":[[0.5,0.4,0.1],[0.1,0.3,0.6]],"obs":[0,1,2]}`
Output: `[0,0,1]` - the classic weather example.
