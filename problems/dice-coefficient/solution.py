
def solve(payload):
    data = payload
    a, b = data["mask_a"], data["mask_b"]
    inter = sum(1 for x,y in zip(a,b) if x==1 and y==1)
    tot = sum(a) + sum(b)
    return 1.0 if tot == 0 else round(2*inter/tot, 4)
