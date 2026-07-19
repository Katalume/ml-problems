The hashing trick maps unbounded vocabularies into a fixed number of buckets with zero memory for a dictionary. For each token, compute a deterministic hash h = sum over characters of (position+1) * ord(char), then increment bucket h mod n_buckets. Return the resulting count vector.

## Input
Your `solve(payload)` function receives: `{"tokens": [str], "n_buckets": int}`.

## Output
A JSON list of n_buckets integer counts.

## Example
Input: `{"tokens":["cat","dog","cat"],"n_buckets":5}`
Output: `[0,3,0,0,0]`
