Q-learning learns action values from experienced transitions - no model of the world needed. Starting from an all-zero Q table (n_states x n_actions), apply the given transitions IN ORDER: for each (s, a, r, s_next, done), the target is r if done else r + gamma * max_a' Q[s_next][a'], and Q[s][a] += alpha * (target - Q[s][a]). Return the final Q table (rounded to 4 decimals) and the greedy policy (argmax action per state, ties -> smaller action).

## Input
Your `solve(payload)` function receives: `{"n_states": int, "n_actions": int, "transitions": [[int,int,float,int,int]], "alpha": float, "gamma": float}` - each transition is [s, a, r, s_next, done].

## Output
`{"Q": [[float]], "policy": [int]}`.

## Example
Input: `{"n_states":2,"n_actions":2,"transitions":[[0,0,1.0,1,0],[1,1,10.0,1,1],[0,0,1.0,1,0]],"alpha":0.5,"gamma":0.9}`
Output: `{"Q":[[3.0,0.0],[0.0,5.0]],"policy":[0,1]}`
