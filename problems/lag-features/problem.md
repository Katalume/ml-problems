Forecasting models eat the past as features. Turn a series into a supervised
dataset of lagged values.

Given a series and a list of lags, build one row per timestep `t` from
`max(lags)` to `n - 1`: the features are `[series[t - lag] for lag in lags]`
(in the given lag order) and the target is `series[t]`.

## Input
`{"series": [float], "lags": [int]}`

## Output
`{"X": [[float]], "y": [float]}`

## Example
Input: `{"series":[1,2,3,4,5],"lags":[1,2]}`
Output: `{"X":[[2,1],[3,2],[4,3]],"y":[3,4,5]}`
