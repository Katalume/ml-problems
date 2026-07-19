How do you take a uniform sample of k items from a stream too big to store? Algorithm R: keep the first k items; for each later item at 0-based position i, draw j = rng.randrange(i+1) and, if j < k, replace reservoir[j] with the item. Seed random.Random(seed) and process the given stream in order; return the final reservoir.

## Input
Your `solve(payload)` function receives: `{"stream": [int], "k": int, "seed": int}` with k <= len(stream).

## Output
The reservoir as a JSON list (its internal order matters and is checked).

## Example
Input: `{"stream":[1,2,3,4,5,6,7,8,9,10],"k":3,"seed":42}`
Output: `[5,2,10]`
