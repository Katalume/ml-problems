Fitting a degree-d polynomial is just linear regression on powers of x. Build the Vandermonde matrix V with V[i][j] = x_i^j for j = 0..degree, then solve the normal equations (V^T V + 1e-9 I) c = V^T y by Gaussian elimination with partial pivoting (the tiny ridge keeps the system solvable). Return the coefficients [c_0, ..., c_degree], constant term first.

## Input
Your `solve(payload)` function receives: `{"x": [float], "y": [float], "degree": int}` with len(x) > degree.

## Output
A JSON list of degree+1 coefficients rounded to 4 decimals.

## Example
Input: `{"x":[0,1,2,3],"y":[1,3,7,13],"degree":2}`
Output: `[1.0,1.0,1.0]`
