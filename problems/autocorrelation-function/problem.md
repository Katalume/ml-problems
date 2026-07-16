The autocorrelation function reveals seasonality and memory in a time series -
the first plot every forecaster draws.

Using the global mean `m` of the series, compute for each lag
`k = 0..max_lag`:

```
acf(k) = sum_{t=0}^{n-k-1} (x_t - m)(x_{t+k} - m)
         --------------------------------------------
         sum_{t=0}^{n-1} (x_t - m)^2
```

(the standard biased estimator - the denominator is always the full lag-0
sum, so `acf(0) = 1`).

## Input
`{"series": [float], "max_lag": int}`

## Output
A JSON list of `max_lag + 1` values, each rounded to 4 decimals.

## Example
Input: `{"series":[1,2,3,4,5],"max_lag":2}`
Output: `[1.0,0.4,-0.1]`
