Heavy-tailed features (income, clicks, counts) train better after a log transform, and log1p handles zeros gracefully. Apply sign(x) * ln(1 + |x|) elementwise to a list - the signed variant that also works for negative values - rounding each result to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"values": [float]}`.

## Output
The transformed list, values rounded to 4 decimals.

## Example
Input: `{"values":[0,9,-99,1000]}`
Output: `[0.0,2.3026,-4.6052,6.9088]`
