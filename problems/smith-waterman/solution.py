
def solve(payload):
    data = payload
    a, b = data["a"], data["b"]; m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    best, bi, bj = 0, 0, 0
    for i in range(1, m+1):
        for j in range(1, n+1):
            s = 2 if a[i-1]==b[j-1] else -1
            dp[i][j] = max(0, dp[i-1][j-1]+s, dp[i-1][j]-2, dp[i][j-1]-2)
            if dp[i][j] > best:
                best, bi, bj = dp[i][j], i, j
    return {"score": best, "end": [bi, bj]}
