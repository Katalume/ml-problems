Z-scoring collapses when outliers inflate the standard deviation; sklearn's RobustScaler subtracts the median and divides by the IQR instead. For each column of a matrix compute the interpolated median and IQR (75th minus 25th interpolated percentile) and transform x to (x - median)/IQR. Columns with IQR 0 map to 0.0.

## Input
Your `solve(payload)` function receives: `{"X": [[float]]}` (row-major matrix).

## Output
The scaled matrix, every value rounded to 4 decimals.

## Example
Input: `{"X":[[1,10],[2,20],[3,30],[4,1000]]}`
Output: `[[-1.0,-0.0588],[-0.3333,-0.0196],[0.3333,0.0196],[1.0,3.8235]]`
