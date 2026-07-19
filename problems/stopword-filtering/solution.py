import re

def solve(payload):
    data = payload
    toks = re.findall(r"[a-z0-9]+", data["text"].lower())
    sw = set(w.lower() for w in data["stopwords"])
    kept = [t for t in toks if t not in sw]
    ratio = round((len(toks)-len(kept))/len(toks), 4) if toks else 0.0
    return {"tokens": kept, "removed_ratio": ratio}
