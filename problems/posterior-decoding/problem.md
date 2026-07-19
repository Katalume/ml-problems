Viterbi finds the jointly most probable PATH; posterior decoding picks, at each step independently, the state with the highest marginal probability - and the two can disagree. Compute scaled forward-backward posteriors gamma[t][s] (normalize alpha columns and reuse the scales in beta, as in the standard Rabiner recipe), then output the per-step argmax states (ties -> smaller state index) and the sequence of maximum posteriors rounded to 4 decimals. All probabilities are strictly positive.

## Input
Your `solve(payload)` function receives: `{"start": [float], "trans": [[float]], "emit": [[float]], "obs": [int]}`.

## Output
`{"states": [int], "posteriors": [float]}`.

## Example
Input: `{"start":[0.6,0.4],"trans":[[0.7,0.3],[0.4,0.6]],"emit":[[0.5,0.4,0.1],[0.1,0.3,0.6]],"obs":[0,1,2]}`
Output: `{"states":[0,0,1],"posteriors":[0.8765,0.6229,0.7879]}`
