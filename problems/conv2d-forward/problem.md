The layer that reads images: slide a kernel over a 2-D input and dot-product at every position. Implement single-channel cross-correlation (no kernel flip, as deep-learning frameworks do) in valid mode with stride s: out[i][j] = bias + sum over (a, b) of x[i*s+a][j*s+b] * k[a][b], for every position where the kernel fits entirely. Return the output map rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"image": [[float]], "kernel": [[float]], "bias": float, "stride": int}`.

## Output
The output matrix as JSON.

## Example
Input: `{"image":[[1,2,3],[4,5,6],[7,8,9]],"kernel":[[1,0],[0,-1]],"bias":0,"stride":1}`
Output: `[[-4,-4],[-4,-4]]`
