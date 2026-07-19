
def solve(payload):
    data = payload
    img, ker = data["image"], data["kernel"]
    kh, kw = len(ker), len(ker[0]); s = data["stride"]
    out = []
    i = 0
    while i + kh <= len(img):
        row = []
        j = 0
        while j + kw <= len(img[0]):
            v = sum(img[i+a][j+b]*ker[a][b] for a in range(kh) for b in range(kw))
            row.append(round(v + data["bias"], 4))
            j += s
        out.append(row)
        i += s
    return out
