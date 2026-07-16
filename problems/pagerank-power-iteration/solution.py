
def pagerank(links, damping, iterations):
    n = len(links)
    r = [1.0 / n] * n
    for _ in range(iterations):
        dangling = sum(r[i] for i in range(n) if not links[i])
        base = (1 - damping) / n + damping * dangling / n
        new_r = [base] * n
        for i in range(n):
            if links[i]:
                share = damping * r[i] / len(links[i])
                for j in links[i]:
                    new_r[j] += share
        r = new_r
    return [round(v, 4) for v in r]

def solve(payload):
    data = payload
    return pagerank(data["links"], data["damping"], data["iterations"])
