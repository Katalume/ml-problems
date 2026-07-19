Percentiles power box plots, SLA dashboards and outlier rules, and the exact convention matters. Implement the linear-interpolation method (numpy's default): with sorted values v and percentile p, the fractional rank is r = p/100 * (n-1); the answer interpolates between v[floor(r)] and v[ceil(r)] by the fractional part.

## Input
Your `solve(payload)` function receives: `{"values": [float], "p": float}` with 0 <= p <= 100.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"values":[1,2,3,4],"p":25}`
Output: `1.75`
