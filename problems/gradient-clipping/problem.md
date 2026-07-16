Exploding gradients kill training runs; clipping by global norm is the
standard defence (it is one flag in every deep-learning framework - here you
implement what the flag does).

Given a gradient vector and `max_norm`: compute the Euclidean norm; if it is
less than or equal to `max_norm`, return the vector unchanged; otherwise
scale **every** component by `max_norm / norm` so the direction is preserved.

## Input
`{"gradient": [float], "max_norm": float}`

## Output
`{"clipped": [float], "original_norm": float}` - everything rounded to 4
decimals.

## Example
Input: `{"gradient":[3,4],"max_norm":1.0}`
Output: `{"clipped":[0.6,0.8],"original_norm":5.0}`
