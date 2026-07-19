Cosine similarity is an angle in disguise; sometimes you want the angle itself in degrees - for interpretability, thresholds, or geometry checks. Compute the angle between two nonzero vectors: theta = arccos(clip(dot(a,b)/(|a||b|), -1, 1)) converted to degrees.

## Input
Your `solve(payload)` function receives: `{"a": [float], "b": [float]}` - both nonzero.

## Output
A single JSON number (degrees) rounded to 4 decimals.

## Example
Input: `{"a":[1,0],"b":[0,2]}`
Output: `90.0`
