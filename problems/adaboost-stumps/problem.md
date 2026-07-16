AdaBoost turns a pile of barely-better-than-random stumps into a strong
classifier - the algorithm that won the 2003 Godel Prize.

Labels are `-1/+1`. Start with uniform weights `w_i = 1/n`. For each of
`rounds` rounds:

1. **Fit a stump** `h(x) = polarity if x[f] > t else -polarity` minimizing
   the weighted error `e = sum of w_i over mistakes`. Candidate thresholds
   are midpoints between consecutive distinct sorted values of each feature;
   polarity is `+1` or `-1`. Ties: smaller feature index, then smaller
   threshold, then polarity `+1`.
2. `alpha = 0.5 * ln((1 - e + 1e-12) / (e + 1e-12))`
3. `w_i *= exp(-alpha * y_i * h(x_i))`, then divide all weights by their sum.

Predict every training point with `sign(sum_r alpha_r * h_r(x))`, where
`sign(0) = +1`.

## Input
`{"X": [[float]], "y": [int], "rounds": int}`

## Output
`{"alphas": [float], "preds": [int]}` - alphas rounded to 4 decimals.

## Example
Input: `{"X":[[1],[2],[3],[4]],"y":[-1,-1,1,1],"rounds":1}`
Output: `{"alphas":[13.8155],"preds":[-1,-1,1,1]}` - one stump separates the data perfectly.
