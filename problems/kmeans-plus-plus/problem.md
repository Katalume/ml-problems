K-means++ fixes k-means' bad-seed problem by choosing initial centers far apart, probabilistically. Seed rng = random.Random(seed). Center 1 is the point at index rng.randrange(n). For each subsequent center: compute D2[i] = squared Euclidean distance from point i to its NEAREST chosen center; draw r = rng.random() * sum(D2); walk the points in index order accumulating D2 and select the first index where the cumulative sum exceeds r (strictly). Repeat until k centers are chosen. Return the chosen indices in selection order.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "k": int, "seed": int}`.

## Output
A JSON list of k point indices.

## Example
Input: `{"X":[[0,0],[0.1,0],[10,10],[10,10.1],[5,5]],"k":3,"seed":11}`
Output: `[3,1,4]`
