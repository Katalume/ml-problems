Shuffling time series data leaks the future into training - the cardinal sin of forecasting. Given unordered samples with timestamps, sort the indices by timestamp ascending (ties by smaller index) and send the chronologically LAST max(1, floor(n*test_ratio)) samples to test, the rest to train. Return both index lists in chronological order.

## Input
Your `solve(payload)` function receives: `{"timestamps": [int], "test_ratio": float}`.

## Output
`{"train": [int], "test": [int]}` - original indices in chronological order.

## Example
Input: `{"timestamps":[30,10,20,40],"test_ratio":0.25}`
Output: `{"train":[1,2,0],"test":[3]}`
