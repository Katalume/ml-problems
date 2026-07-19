The Tukey fence is the classic quick outlier test. Compute Q1 and Q3 with the linear-interpolation percentile convention (fractional rank p/100*(n-1)), the IQR = Q3-Q1, and flag every value outside [Q1 - 1.5*IQR, Q3 + 1.5*IQR]. Return the sorted outlier values and the two fences.

## Input
Your `solve(payload)` function receives: `{"values": [float]}` with at least 4 values.

## Output
`{"low": float, "high": float, "outliers": [float]}` - fences rounded to 4 decimals, outliers sorted ascending.

## Example
Input: `{"values":[1,2,2,3,3,3,4,100]}`
Output: `{"low":0.125,"high":5.125,"outliers":[100]}`
