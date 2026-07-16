Linear models learn curves when you hand them polynomial features - the
classic capacity upgrade before reaching for trees or nets.

Expand each row `[x_1, ..., x_d]` to degree 2 in **exactly** this order:

```
[1] + [x_1, ..., x_d] + [x_i * x_j  for i in 1..d, j in i..d]
```

(bias, the original features, then upper-triangle products including squares).

## Input
`{"X": [[float]]}`

## Output
The expanded matrix, every value rounded to 4 decimals.

## Example
Input: `{"X":[[2,3]]}`
Output: `[[1.0,2.0,3.0,4.0,6.0,9.0]]`
