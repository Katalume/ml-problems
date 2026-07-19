Projection is the geometric heart of least squares: the regression prediction IS the projection of the target onto the feature space. Project vector a onto vector b: proj = (dot(a,b) / dot(b,b)) * b, and also report the scalar coefficient dot(a,b)/dot(b,b). b is never the zero vector.

## Input
Your `solve(payload)` function receives: `{"a": [float], "b": [float]}`.

## Output
`{"scalar": float, "vector": [float]}`, everything rounded to 4 decimals.

## Example
Input: `{"a":[3,4],"b":[1,0]}`
Output: `{"scalar":3.0,"vector":[3.0,0.0]}`
