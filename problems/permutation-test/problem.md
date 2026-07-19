Does group A really outperform group B, or is the gap luck? The permutation test answers without distributional assumptions. Observe diff = mean(A) - mean(B). Seed random.Random(seed); for each of n_perm rounds shuffle the pooled values with rng.shuffle, split at len(A), and record the permuted difference. The p-value is the fraction of rounds where |permuted diff| >= |observed diff|.

## Input
Your `solve(payload)` function receives: `{"a": [float], "b": [float], "n_perm": int, "seed": int}`.

## Output
`{"observed": float, "p_value": float}`, each rounded to 4 decimals.

## Example
Input: `{"a":[10,11,12],"b":[1,2,3],"n_perm":300,"seed":3}`
Output: `{"observed":9.0,"p_value":0.1033}`
