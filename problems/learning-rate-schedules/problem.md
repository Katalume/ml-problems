Training recipes live or die by their learning-rate schedule. Given a base rate and total epochs, compute the rate at each requested epoch (0-based) under three schedules: step decay lr*gamma^floor(epoch/step_size); exponential decay lr*gamma^epoch; cosine annealing 0.5*lr*(1 + cos(pi*epoch/(total-1))) (define the cosine schedule as lr itself when total == 1).

## Input
Your `solve(payload)` function receives: `{"lr": float, "total": int, "step_size": int, "gamma": float, "epochs": [int]}`.

## Output
`{"step": [float], "exponential": [float], "cosine": [float]}` - each aligned with the requested epochs, rounded to 6 decimals.

## Example
Input: `{"lr":0.1,"total":10,"step_size":3,"gamma":0.5,"epochs":[0,3,9]}`
Output: `{"step":[0.1,0.05,0.0125],"exponential":[0.1,0.0125,0.000195],"cosine":[0.1,0.075,0.0]}`
