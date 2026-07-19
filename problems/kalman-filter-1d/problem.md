The Kalman filter optimally fuses a noisy measurement stream with a motion model - the estimator inside GPS, robotics and finance. For the 1-D random-walk model (state x, process variance Q, measurement variance R_var), start from mean mu0 and variance P0. For each measurement z: PREDICT mu = mu, P = P + Q; UPDATE with gain K = P/(P + R_var), mu = mu + K(z - mu), P = (1-K)P. Return the filtered means and variances after each update.

## Input
Your `solve(payload)` function receives: `{"z": [float], "mu0": float, "P0": float, "Q": float, "R": float}`.

## Output
`{"means": [float], "variances": [float]}` - all rounded to 4 decimals.

## Example
Input: `{"z":[1.0,1.2,0.9,1.1],"mu0":0.0,"P0":1.0,"Q":0.01,"R":0.1}`
Output: `{"means":[0.9099,1.0557,0.9971,1.0303],"variances":[0.091,0.0502,0.0376,0.0322]}`
