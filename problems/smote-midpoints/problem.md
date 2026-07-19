SMOTE's core idea, deterministic edition: create synthetic minority samples by interpolating between real ones. For every minority-class point (class 1), find its nearest OTHER minority point by Euclidean distance (ties -> smaller index) and emit the midpoint of the pair. Return the synthetic points in minority-point order, each coordinate rounded to 4 decimals. At least two minority points are guaranteed.

## Input
Your `solve(payload)` function receives: `{"X": [[float]], "y": [int]}` with 0/1 labels.

## Output
A JSON list of synthetic points (one per minority sample).

## Example
Input: `{"X":[[0,0],[10,10],[1,1],[9,9]],"y":[1,0,1,0]}`
Output: `[[0.5,0.5],[0.5,0.5]]`
