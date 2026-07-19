Sparse data should stay sparse: max-abs scaling divides each column by its maximum absolute value, mapping everything into [-1, 1] without shifting zeros. Implement it per column; a column whose maximum absolute value is 0 stays all zeros.

## Input
Your `solve(payload)` function receives: `{"X": [[float]]}`.

## Output
The scaled matrix, values rounded to 4 decimals.

## Example
Input: `{"X":[[1,-10],[2,5],[-4,0]]}`
Output: `[[0.25,-1.0],[0.5,0.5],[-1.0,0.0]]`
