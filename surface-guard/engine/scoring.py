
def score_finding(f):
    score = 0
    if f.get("impact") == "high": score += 3
    if f.get("remote", True): score += 2
    if f.get("auth_required") is False: score += 2
    if f.get("confidence","high") == "high": score += 1

    sev = "LOW"
    if score >= 7: sev = "HIGH"
    elif score >= 4: sev = "MEDIUM"

    f["score"] = score
    f["severity"] = sev
    return f
