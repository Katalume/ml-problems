Decision trees grow by repeatedly choosing the split that minimizes impurity.
Implement that choice for a single numeric feature (a decision stump).

Given feature values and integer class labels, consider as candidate
thresholds the **midpoints between consecutive distinct sorted values**. A
threshold `t` sends samples with `value <= t` left and the rest right. Score
each candidate by the weighted Gini impurity

```
G(side) = 1 - sum_c (count_c / n_side)^2
score(t) = (n_left / n) * G(left) + (n_right / n) * G(right)
```

Return the threshold with the lowest score; break ties by the **smallest**
threshold.

## Input
`{"values": [float], "labels": [int]}`

## Output
`{"threshold": float, "gini": float}`, both rounded to 4 decimals.

## Example
Input: `{"values":[1,2,3,4],"labels":[0,0,1,1]}`
Output: `{"threshold":2.5,"gini":0.0}` - splitting between 2 and 3 separates the classes perfectly.
