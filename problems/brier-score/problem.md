The Brier score is the mean squared error of probability forecasts - the weather forecaster's metric since 1950. Given binary outcomes and predicted probabilities, compute mean((p - y)^2). A perfect forecaster scores 0; always predicting 0.5 scores 0.25.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "probs": [float]}`.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"y_true":[1,0],"probs":[0.8,0.3]}`
Output: `0.065`
