The forward algorithm answers "how likely is this observation sequence under
the model at all" - the quantity you train HMMs to maximize.

Work in log space (`ln(0) = -inf`). With start probabilities, transition
matrix `trans[i][j]` and emission matrix `emit[s][o]`:

```
alpha[0][s] = ln(start[s]) + ln(emit[s][obs[0]])
alpha[t][s] = logsumexp over p of ( alpha[t-1][p] + ln(trans[p][s]) )
              + ln(emit[s][obs[t]])
log_likelihood = logsumexp over s of alpha[T-1][s]
```

`logsumexp(values)` = `m + ln(sum(exp(v - m)))` with `m = max(values)`
(all `-inf` -> `-inf`).

## Input
`{"start": [float], "trans": [[float]], "emit": [[float]], "obs": [int]}`

## Output
A single JSON number - the log likelihood rounded to 4 decimals.

## Example
Input: `{"start":[0.6,0.4],"trans":[[0.7,0.3],[0.4,0.6]],"emit":[[0.5,0.4,0.1],[0.1,0.3,0.6]],"obs":[0,1,2]}`
Output: `-3.9199`
