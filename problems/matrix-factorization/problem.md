Netflix-style recommendation: factor the rating matrix into user and item embeddings. Ratings R contain JSON nulls for unobserved cells. Initialize U (n_users x rank) then V (n_items x rank) from rng = random.Random(seed), filling ROW-MAJOR with rng.uniform(-0.1, 0.1) - U completely first, then V. Then run `epochs` sweeps: visit observed cells in row-major order; for each, err = R[u][i] - dot(U[u], V[i]), then for every factor f SIMULTANEOUSLY update U[u][f] += lr*(err*V[i][f] - reg*U[u][f]) and V[i][f] += lr*(err*U[u][f] - reg*V[i][f]) using the OLD values of both. Return the observed-cell RMSE and the completed prediction matrix, rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"R": [[float | null]], "rank": int, "lr": float, "reg": float, "epochs": int, "seed": int}`.

## Output
`{"rmse": float, "pred": [[float]]}`.

## Example
Input: `{"R":[[5,null],[null,1]],"rank":1,"lr":0.05,"reg":0.01,"epochs":50,"seed":4}`
Output: `{"rmse":0.4122,"pred":[[4.99,1.4418],[1.4439,0.4172]]}`
