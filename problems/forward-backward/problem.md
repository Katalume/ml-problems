Viterbi gives the single best path; forward-backward gives the per-step posterior probability of EACH state - what you need for soft labeling and EM training. Compute scaled forward variables (normalize each alpha column to sum 1, saving the scales), backward variables (using the same scales), and gamma[t][s] = alpha[t][s]*beta[t][s] normalized per step. Return gamma rounded to 4 decimals. Probabilities are strictly positive in the tests.

## Input
Your `solve(payload)` function receives: `{"start": [float], "trans": [[float]], "emit": [[float]], "obs": [int]}`.

## Output
The T x S gamma matrix as JSON.

## Example
Input: `{"start":[0.6,0.4],"trans":[[0.7,0.3],[0.4,0.6]],"emit":[[0.5,0.4,0.1],[0.1,0.3,0.6]],"obs":[0,2]}`
Output: `[[0.8242,0.1758],[0.2484,0.7516]]`
