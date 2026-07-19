One principal component shows the main axis; two let you actually plot the data. Center the columns of X and form C = X_c^T X_c / n. Extract PC1 by power iteration (300 steps from v = [1,...,1]/sqrt(d), normalizing each step). DEFLATE: C2 = C - lambda1 * v1 v1^T with lambda1 = v1^T C v1, and repeat the same iteration on C2 for PC2. Sign convention per component: the entry with the largest absolute value (ties -> lower index) must be positive. Return both components, both eigenvalues, and the n x 2 projection X_c [v1 v2], all rounded to 4 decimals. Tests have well-separated eigenvalues.

## Input
Your `solve(payload)` function receives: `{"X": [[float]]}` with at least 2 features.

## Output
`{"pc1": [float], "pc2": [float], "eig1": float, "eig2": float, "projection": [[float]]}`.

## Example
Input: `{"X":[[2.5,2.4,0.5],[0.5,0.7,0.1],[2.2,2.9,0.6],[1.9,2.2,0.4],[3.1,3.0,0.7],[2.3,2.7,0.5]]}`
Output: `{"pc1":[0.7079,0.6861,0.1676],"pc2":[-0.7004,0.7125,0.0419],"eig1":1.2281,"eig2":0.0392,"projection":[[0.3577,-0.2311],[-2.2916,-0.0582],[0.5052,0.3395],[-0....`
