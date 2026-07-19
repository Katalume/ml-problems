F1 weighs precision and recall equally, but a spam filter wants precision-heavy F0.5 while a cancer screen wants recall-heavy F2. Compute F_beta = (1+beta^2) * P * R / (beta^2 * P + R) for each beta in the given list, with precision and recall defined as usual (0 when their denominators are 0) and F_beta = 0 when the combined denominator is 0.

## Input
Your `solve(payload)` function receives: `{"y_true": [int], "y_pred": [int], "betas": [float]}`.

## Output
A JSON list of F-beta scores aligned with betas, each rounded to 4 decimals.

## Example
Input: `{"y_true":[1,1,1,0],"y_pred":[1,0,0,0],"betas":[0.5,1,2]}`
Output: `[0.7143,0.5,0.3846]`
