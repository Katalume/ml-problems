Standardization (z-scoring) rescales each feature column to zero mean and unit
variance, and is a prerequisite for many distance- and gradient-based models.

Given a numeric matrix, transform every column: subtract the column mean and
divide by the column's **population** standard deviation (`ddof = 0`). If a
column is constant (standard deviation 0), output 0.0 for every entry in it.

## Input
Your `solve(payload)` function receives: `{"X": [[float]]}` (row-major matrix).

## Output
The standardized matrix as JSON, every value rounded to 4 decimals.

## Example
Input: `{"X":[[1,2],[3,4]]}`
Output: `[[-1.0,-1.0],[1.0,1.0]]`
