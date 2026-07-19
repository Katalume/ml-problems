Bagging is variance reduction by voting over bootstrap replicas. Seed random.Random(seed). For each of T rounds: draw a bootstrap sample of n indices with rng.randrange(n) (in order), fit a decision stump on the sampled data - the (feature, midpoint-threshold, left/right majority-label) tuple minimizing training error on the SAMPLE with ties -> smaller feature, smaller threshold (leaf majority ties -> 0; if the sample admits no split, the stump is a constant majority predictor) - then record it. The forest classifies each test row by majority vote over the T stumps (ties -> 0).

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [int], "X_test": [[float]], "T": int, "seed": int}`.

## Output
A JSON list of forest predictions for X_test.

## Example
Input: `{"X":[[1],[2],[3],[4]],"y":[0,0,1,1],"X_test":[[1.5],[3.5]],"T":5,"seed":9}`
Output: `[0,1]`
