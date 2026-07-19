Pooling downsamples a signal while keeping its strongest activations. For window size k and stride s over signal x, compute non-overlapping-or-strided windows in valid mode (each window fully inside x): the max-pool takes each window's maximum, the avg-pool its mean. Return both output lists (avg rounded to 4 decimals).

## Input
Your `solve(payload)` function receives: `{"x": [float], "k": int, "stride": int}` with len(x) >= k.

## Output
`{"max": [float], "avg": [float]}`.

## Example
Input: `{"x":[1,3,2,5,4,6],"k":2,"stride":2}`
Output: `{"max":[3,5,6],"avg":[2.0,3.5,5.0]}`
