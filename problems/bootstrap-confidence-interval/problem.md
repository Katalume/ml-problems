The bootstrap gets confidence intervals without formulas: resample with replacement, recompute the statistic, read off percentiles. Seed random.Random(seed); for each of n_boot rounds draw len(values) samples with rng.randrange(len(values)) (in order) and record the resample mean. Return the mean of the bootstrap means and the [2.5th, 97.5th] interpolated percentiles of the sorted bootstrap distribution.

## Input
Your `solve(payload)` function receives: `{"values": [float], "n_boot": int, "seed": int}`.

## Output
`{"mean": float, "low": float, "high": float}`, all rounded to 4 decimals.

## Example
Input: `{"values":[1,2,3,4,5],"n_boot":200,"seed":7}`
Output: `{"mean":2.93,"low":1.8,"high":4.0}`
