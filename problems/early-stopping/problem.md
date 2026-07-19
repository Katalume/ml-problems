Early stopping is regularization by impatience: quit when validation stops improving. Walk the validation-loss series with the given patience and min_delta. An epoch IMPROVES when its loss < best_so_far - min_delta (strictly); improvement resets the counter and updates the best. When the counter reaches patience, training stops AT that epoch. Return the stop epoch (or the last epoch if never triggered), the best epoch, and the best loss.

## Input
Your `solve(payload)` function receives: `{"losses": [float], "patience": int, "min_delta": float}`.

## Output
`{"stopped_at": int, "best_epoch": int, "best_loss": float}` (loss rounded to 6).

## Example
Input: `{"losses":[1.0,0.8,0.79,0.795,0.8,0.81],"patience":2,"min_delta":0.05}`
Output: `{"stopped_at":3,"best_epoch":1,"best_loss":0.8}`
