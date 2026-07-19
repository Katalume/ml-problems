import math

def solve(payload):
    data = payload
    lr, T = data["lr"], data["total"]
    st, ex, co = [], [], []
    for e in data["epochs"]:
        st.append(round(lr*data["gamma"]**(e//data["step_size"]), 6))
        ex.append(round(lr*data["gamma"]**e, 6))
        c = lr if T == 1 else 0.5*lr*(1+math.cos(math.pi*e/(T-1)))
        co.append(round(c, 6))
    return {"step": st, "exponential": ex, "cosine": co}
