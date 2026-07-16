Edit distance counts the minimum single-character insertions, deletions and
substitutions turning one string into another - the workhorse of
spell-checking, fuzzy matching, and bioinformatics.

Compute the Levenshtein distance with dynamic programming:

```
dp[i][0] = i,  dp[0][j] = j
dp[i][j] = min( dp[i-1][j] + 1,                        # delete
                dp[i][j-1] + 1,                        # insert
                dp[i-1][j-1] + (a[i-1] != b[j-1]) )    # substitute
```

## Input
`{"a": str, "b": str}`

## Output
A single JSON integer.

## Example
Input: `{"a":"kitten","b":"sitting"}`
Output: `3`
