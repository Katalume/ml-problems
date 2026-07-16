Label encoding turns category strings into integer codes - the compact cousin
of one-hot encoding, right for tree models and target labels.

Assign code `i` to the `i`-th category in **sorted** order of the unique
values, then encode the whole input list.

## Input
`{"values": [str]}`

## Output
`{"classes": [str], "encoded": [int]}` - sorted classes and the code of every
input value in order.

## Example
Input: `{"values":["red","blue","red","green"]}`
Output: `{"classes":["blue","green","red"],"encoded":[2,0,2,1]}`
