The AR(1) model x_t = c + phi*x_{t-1} + noise is the fruit fly of time-series analysis. Fit it by the Yule-Walker/least-squares moment estimates: with series mean m, phi = sum_t (x_t - m)(x_{t+1} - m) / sum_t (x_t - m)^2 (sums over the n-1 lag pairs against the FULL-series mean), and c = m*(1 - phi). Then forecast h steps ahead from the last observation: f_1 = c + phi*x_n, f_k = c + phi*f_{k-1}. Return phi, c and the forecasts.

## Input
Your `solve(payload)` function receives: `{"series": [float], "h": int}` - series not constant, length >= 3.

## Output
`{"phi": float, "c": float, "forecasts": [float]}` - all rounded to 4 decimals.

## Example
Input: `{"series":[1,2,3,4,5,6],"h":3}`
Output: `{"phi":0.7778,"c":0.7778,"forecasts":[5.4444,5.0123,4.6763]}`
