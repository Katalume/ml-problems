Real datasets have holes. The simplest respectable fix is mean imputation:
replace each missing entry with its column's average.

Given a matrix where missing values are JSON `null`, replace every null with
the mean of the **non-null** values in its column. If a column is entirely
null, use 0.0. Output every value rounded to 4 decimals.

## Input
`{"X": [[float | null]]}`

## Output
The completed matrix as JSON, all values rounded to 4 decimals.

## Example
Input: `{"X":[[1,null],[3,4]]}`
Output: `[[1.0,4.0],[3.0,4.0]]`
