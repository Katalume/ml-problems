The mean gets all the attention, but robust exploratory analysis starts with the median and the mode. Given a list of integers, compute the median (average of the two middle values for even length, exact middle otherwise) and the mode (the most frequent value; if several values tie, return the smallest).

## Input
Your `solve(payload)` function receives: `{"values": [int]}`

## Output
`{"median": float, "mode": int}` - median rounded to 4 decimals.

## Example
Input: `{"values":[5,3,1,3,4]}`
Output: `{"median":3.0,"mode":3}`
