Before improving a policy you must know how good it is. For a known MDP - transition probabilities P[s][a][s'], rewards R[s][a], a deterministic policy pi (action per state), discount gamma - run exactly `sweeps` synchronous Bellman backups from V = 0: V_new[s] = R[s][pi[s]] + gamma * sum_s' P[s][pi[s]][s'] * V[s'] (all states updated from the OLD V each sweep). Return the final value function rounded to 4 decimals.

## Input
Your `solve(payload)` function receives: `{"P": [[[float]]], "R": [[float]], "policy": [int], "gamma": float, "sweeps": int}`.

## Output
A JSON list - V for each state.

## Example
Input: `{"P":[[[0,1],[1,0]],[[0,1],[1,0]]],"R":[[1,0],[0,5]],"policy":[0,1],"gamma":0.9,"sweeps":50}`
Output: `[28.7982,30.8926]`
