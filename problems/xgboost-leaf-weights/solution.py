
def solve(payload):
    data = payload
    g, h = data["g"], data["h"]
    def agg(idx): return sum(g[i] for i in idx), sum(h[i] for i in idx)
    GL, HL = agg(data["left"]); GR, HR = agg(data["right"])
    G, Hs = GL+GR, HL+HR
    lam = data["lam"]
    gain = 0.5*(GL*GL/(HL+lam) + GR*GR/(HR+lam) - G*G/(Hs+lam)) - data["gamma"]
    return {"w_left": round(-GL/(HL+lam),6), "w_right": round(-GR/(HR+lam),6),
            "gain": round(gain,6)}
