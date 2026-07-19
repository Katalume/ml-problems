Simple exponential smoothing is the workhorse one-line forecaster: each smoothed value blends the newest observation with the running estimate. With smoothing factor alpha, s_0 = x_0 and s_t = alpha*x_t + (1-alpha)*s_{t-1}. Return the full smoothed series and the one-step-ahead forecast (which equals the last smoothed value).

## Input
Your `solve(payload)` function receives: `{"series": [float], "alpha": float}` with 0 < alpha <= 1.

## Output
`{"smoothed": [float], "forecast": float}`, all rounded to 4 decimals.

## Example
Input: `{"series":[10,12,11,15],"alpha":0.5}`
Output: `{"smoothed":[10.0,11.0,11.0,13.0],"forecast":13.0}`
