Min-max scaling maps every feature into the [0, 1] interval and is the standard
preprocessing step for neural networks and distance-based models when the
feature distribution is bounded.

For each column of the input matrix compute the column minimum and maximum,
then transform every value to `(x - min) / (max - min)`. If a column is
constant (`max == min`), output 0.0 for that whole column.

## Input
Your `solve(payload)` function receives: `{"X": [[float]]}` (row-major matrix).

## Output
The scaled matrix as JSON, every value rounded to 4 decimals.

## Example
Input: `{"X":[[1,10],[2,20],[3,30]]}`
Output: `[[0.0,0.0],[0.5,0.5],[1.0,1.0]]`
