Discretization turns continuous features into categorical bins - useful for
naive Bayes, histogram features, and interpretability.

Split the range `[min(values), max(values)]` into `k` equal-width intervals.
Assign each value the bin index `floor((v - min) / width)`, **clamped** to
`k - 1` so the maximum lands in the last bin. If all values are equal
(width 0), every value goes to bin 0.

## Input
`{"values": [float], "bins": int}`

## Output
`{"bin_edges": [float], "assignments": [int]}` - the k+1 edges (rounded to 4
decimals) and each value's bin.

## Example
Input: `{"values":[0,5,10],"bins":2}`
Output: `{"bin_edges":[0.0,5.0,10.0],"assignments":[0,1,1]}`
