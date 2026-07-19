Dropout randomly silences units during training; INVERTED dropout also rescales the survivors by 1/(1-p) so the expected activation stays constant and inference needs no correction. Seed random.Random(seed); for each activation IN ORDER draw u = rng.random(): if u < p the unit drops (output 0), otherwise output x/(1-p). Return the output list (rounded to 4 decimals) and the binary keep-mask.

## Input
Your `solve(payload)` function receives: `{"x": [float], "p": float, "seed": int}` with 0 <= p < 1.

## Output
`{"out": [float], "mask": [int]}` - mask 1 = kept.

## Example
Input: `{"x":[1,2,3,4],"p":0.5,"seed":1}`
Output: `{"out":[0.0,4.0,6.0,0.0],"mask":[0,1,1,0]}`
