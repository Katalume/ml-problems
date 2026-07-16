
def apriori(transactions, min_support):
    # TODO: level-wise join + prune + count; order by (size, lexicographic).
    return []

def solve(payload):
    data = payload
    return apriori(data["transactions"], data["min_support"])
