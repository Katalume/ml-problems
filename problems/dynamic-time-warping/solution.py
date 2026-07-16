import math

def dtw(a, b):
    prev = [math.inf] * (len(b) + 1)
    prev[0] = 0.0
    for i in range(1, len(a) + 1):
        cur = [math.inf] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            cost = abs(a[i - 1] - b[j - 1])
            cur[j] = cost + min(prev[j], cur[j - 1], prev[j - 1])
        prev = cur
    return round(prev[len(b)], 4)

def solve(payload):
    data = payload
    return dtw(data["a"], data["b"])
