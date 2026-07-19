
def solve(payload):
    data = payload
    a, b = data["a"], data["b"]; m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1): dp[i][0] = -2*i
    for j in range(1, n+1): dp[0][j] = -2*j
    for i in range(1, m+1):
        for j in range(1, n+1):
            diag = dp[i-1][j-1] + (1 if a[i-1]==b[j-1] else -1)
            dp[i][j] = max(diag, dp[i-1][j]-2, dp[i][j-1]-2)
    ra, rb = [], []
    i, j = m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i-1][j-1] + (1 if a[i-1]==b[j-1] else -1):
            ra.append(a[i-1]); rb.append(b[j-1]); i -= 1; j -= 1
        elif i > 0 and dp[i][j] == dp[i-1][j]-2:
            ra.append(a[i-1]); rb.append("-"); i -= 1
        else:
            ra.append("-"); rb.append(b[j-1]); j -= 1
    return {"score": dp[m][n], "aligned_a": "".join(reversed(ra)), "aligned_b": "".join(reversed(rb))}
