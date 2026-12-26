from .models import rows, save


def balance(user):
    total = 100
    for tx in rows("transfer"):
        if tx.data["sender"] == user:
            total -= tx.data["amount"]
        if tx.data["receiver"] == user:
            total += tx.data["amount"]
    return total


def handle(action, body):
    if action == "schedule":
        if body["sender"] == body["receiver"] or body["amount"] <= 0 or body["interval"] <= 0:
            return 400, {}
        save("plan", **body)
        return 201, {}
    if action == "list":
        return 200, [p.data for p in rows("plan").filter(data__sender=body["sender"])]
    if action == "run":
        for plan in rows("plan"):
            p = plan.data
            if p["due"] > body["day"] or balance(p["sender"]) < p["amount"]:
                continue
            save("transfer", sender=p["sender"], receiver=p["receiver"], amount=p["amount"])
            p["due"] += p["interval"]
            plan.save()
        return 200, {}
    if action == "ledger":
        return 200, [r.data for r in rows("transfer")]
    if action == "balance":
        return 200, balance(body["user"])
    return 404, {}
