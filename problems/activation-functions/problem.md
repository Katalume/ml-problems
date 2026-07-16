Activation functions give neural networks their nonlinearity. Apply the three
classics elementwise to an input vector:

- `relu(x) = max(0, x)`
- `sigmoid(x) = 1 / (1 + exp(-x))` - use the numerically stable form (split
  on the sign of `x` so `exp` never receives a large positive argument)
- `tanh(x)` - the standard library has it

## Input
`{"x": [float]}`

## Output
`{"relu": [float], "sigmoid": [float], "tanh": [float]}`, all rounded to 4
decimals.

## Example
Input: `{"x":[-1,0,2]}`
Output: `{"relu":[0.0,0.0,2.0],"sigmoid":[0.2689,0.5,0.8808],"tanh":[-0.7616,0.0,0.964]}`
