Models cannot consume raw category strings - one-hot encoding turns each
category into its own indicator column.

Given a list of category strings, let the columns be the **sorted unique**
categories. Encode every value as a row of 0s with a single 1 in its
category's column.

## Input
`{"values": [str]}`

## Output
`{"categories": [str], "encoded": [[int]]}` - the sorted category list and
one indicator row per input value, in input order.

## Example
Input: `{"values":["cat","dog","cat"]}`
Output: `{"categories":["cat","dog"],"encoded":[[1,0],[0,1],[1,0]]}`
