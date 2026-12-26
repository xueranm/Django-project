from .models import rows, save


def handle(action, body):
    team = body.get("team", "").strip()
    issues = rows("issue").filter(data__team=team)
    if action == "board":
        return 200, [r.data for r in issues]
    if action != "create":
        return 404, {}
    if not team or not body.get("title", ""):
        return 400, {}
    if body.get("parent") and not rows('issue').filter(data__key=body["parent"]).exists():
        return 400, {}
    # This lab has no delete endpoint, so sequence numbers are contiguous.
    key = f"{team}-{rows('issue').count() + 1}"
    body.update(team=team, key=key)
    save("draft", **body)
    save("audit", key=key)
    return 201, body
