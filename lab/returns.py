def handle(action, body):
    if action != "evaluate":
        return 404, {}
    if body["category"] == "final":
        return 200, {"decision": "reject", "reason": "category"}
    if body["days"] > 30:
        return 200, {"decision": "reject", "reason": "late"}
    history = body["own"] + sum(body["linked"])
    score = history * 10 + (30 if body["value"] >= 500 else 0)
    decision = "reject" if score >= 80 else "review" if score >= 40 else "approve"
    return 200, {"decision": decision, "reason": "risk", "score": score}
