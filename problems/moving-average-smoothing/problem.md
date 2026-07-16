The moving average is the simplest time-series smoother and a bread-and-butter
feature in forecasting pipelines.

Given a series and a window size `w`, output the averages of every
consecutive window: position `i` covers `series[i .. i+w-1]`, producing
`n - w + 1` values. Keep a running sum so large inputs stay fast.

## Input
`{"series": [float], "window": int}`

## Output
A JSON list of the window means, each rounded to 4 decimals.

## Example
Input: `{"series":[1,2,3,4,5],"window":3}`
Output: `[2.0,3.0,4.0]`
