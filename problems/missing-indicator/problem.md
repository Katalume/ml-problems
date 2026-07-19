Whether a value is missing is often signal in itself (a skipped income field says something). For each column of a matrix containing JSON nulls, append a companion 0/1 indicator column marking missingness, and fill the original nulls with 0.0. Output the widened matrix: first the filled originals, then the indicators, column order preserved.

## Input
Your `solve(payload)` function receives: `{"X": [[float | null]]}`.

## Output
The widened matrix - for input shape (r, c) the output is (r, 2c).

## Example
Input: `{"X":[[1,null],[null,5]]}`
Output: `[[1,0.0,0,1],[0.0,5,1,0]]`
