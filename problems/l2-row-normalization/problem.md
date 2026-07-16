Unit-normalizing rows makes dot products equal cosine similarities - the
standard trick behind embedding search and many kernel methods.

Divide each row of the matrix by its Euclidean (L2) norm. A row of all zeros
has norm 0 and must stay all zeros.

## Input
`{"X": [[float]]}`

## Output
The row-normalized matrix, every value rounded to 4 decimals.

## Example
Input: `{"X":[[3,4],[0,0]]}`
Output: `[[0.6,0.8],[0.0,0.0]]`
