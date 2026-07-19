Quantile forecasts (P10/P50/P90) are judged by pinball loss, which penalises over- and under-prediction asymmetrically. For quantile q and each pair (y, p): the loss is q*(y-p) when y >= p, else (1-q)*(p-y). Compute the mean pinball loss for EACH quantile in the given list against its own prediction series.

## Input
Your `solve(payload)` function receives: `{"y_true": [float], "preds": [[float]], "quantiles": [float]}` - preds[i] is the prediction list for quantiles[i].

## Output
A JSON list of mean losses (one per quantile), each rounded to 4 decimals.

## Example
Input: `{"y_true":[10,20],"preds":[[8,25],[12,18]],"quantiles":[0.9,0.5]}`
Output: `[1.15,1.0]`
