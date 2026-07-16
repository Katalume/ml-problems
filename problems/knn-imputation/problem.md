Mean imputation ignores structure; KNN imputation fills each hole using the
most similar rows.

Distance between rows `u`, `v`: over columns observed in **both**,
`sqrt( mean( (u_c - v_c)^2 ) )`. Rows sharing no observed column are at
infinite distance.

For each missing cell `(r, c)`: candidate donors are rows with column `c`
observed and finite distance to `r`. Take the `k` nearest (ties -> smaller
row index) and impute the **mean of their column-`c` values** (fewer than `k`
donors: use them all). No donors at all: use the column mean over observed
values (all-empty column: 0.0). Imputations use the ORIGINAL data only.

## Input
`{"X": [[float | null]], "k": int}`

## Output
The completed matrix, every value rounded to 4 decimals.

## Example
Input: `{"X":[[1,10],[1.1,null],[9,90]],"k":1}`
Output: `[[1.0,10.0],[1.1,10.0],[9.0,90.0]]` - row 1's nearest donor is row 0.
