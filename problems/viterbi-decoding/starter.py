import json
import sys

def viterbi(start, trans, emit, obs):
    # TODO: log-space DP with backpointers. Zero prob -> -inf.
    # Ties -> smallest state index (strict > while scanning in order).
    return [0] * len(obs)

data = json.loads(sys.stdin.read())
print(json.dumps(viterbi(data["start"], data["trans"], data["emit"], data["obs"])))
