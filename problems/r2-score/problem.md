R-squared reports the fraction of the target's variance a regressor explains:
1.0 is perfect, 0.0 means no better than predicting the mean, and negative
means actively worse.

```
SS_res = sum((y_i - p_i)^2)
SS_tot = sum((y_i - mean(y))^2)
R^2 = 1 - SS_res / SS_tot
```

## Input
`{"y_true": [float], "y_pred": [float]}`

## Output
A single JSON number rounded to 4 decimals (may be negative).

## Example
Input: `{"y_true":[1,2,3],"y_pred":[1,2,3]}`
Output: `1.0`
