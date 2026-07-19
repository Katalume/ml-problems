Two annotators can agree 80% of the time by pure chance if one label dominates - Cohen's kappa corrects for that. For two equal-length label lists compute observed agreement p_o (fraction equal) and expected agreement p_e = sum over labels of (freq in A) * (freq in B), then kappa = (p_o - p_e)/(1 - p_e); define kappa = 1.0 when p_e = 1.

## Input
Your `solve(payload)` function receives: `{"rater_a": [int], "rater_b": [int]}`.

## Output
A single JSON number rounded to 4 decimals.

## Example
Input: `{"rater_a":[0,0,1,1],"rater_b":[0,0,1,0]}`
Output: `0.5`
