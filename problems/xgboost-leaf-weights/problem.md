XGBoost's magic is closed-form leaf optimization from first and second derivatives. Given per-sample gradients g and hessians h, regularization lambda and gamma: the optimal weight of a leaf holding sample set S is w* = -G/(H + lambda) with G = sum g, H = sum h, and its quality is score(S) = G^2/(H + lambda). For the proposed split into left indices L and right indices R (a partition of all samples), compute both leaf weights and the split gain = 0.5*(score(L) + score(R) - score(all)) - gamma. Round everything to 6 decimals.

## Input
Your `solve(payload)` function receives: `{"g": [float], "h": [float], "left": [int], "right": [int], "lam": float, "gamma": float}`.

## Output
`{"w_left": float, "w_right": float, "gain": float}`.

## Example
Input: `{"g":[-2,-1,3,4],"h":[1,1,1,1],"left":[0,1],"right":[2,3],"lam":1.0,"gamma":0.1}`
Output: `{"w_left":1.0,"w_right":-2.333333,"gain":7.966667}`
