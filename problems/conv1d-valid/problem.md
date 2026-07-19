Convolution is pattern matching by sliding dot products. Implement cross-correlation as deep-learning frameworks do (no kernel flip): for signal x and kernel w with stride s, output[i] = sum_j x[i*s + j] * w[j] + bias, for every window that fits entirely inside the signal (valid mode). Return the output rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"x": [float], "w": [float], "bias": float, "stride": int}` with len(x) >= len(w).

## Output
The output list as JSON.

## Example
Input: `{"x":[1,2,3,4,5],"w":[1,0,-1],"bias":0,"stride":1}`
Output: `[-2,-2,-2]`
