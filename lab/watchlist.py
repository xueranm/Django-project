from .models import rows, save


def handle(action, body):
    user = body["user"]
    items = rows("saved").filter(data__user=user)
    if action == "list":
        return 200, [r.data["movie"] for r in items]
    movie = body["movie"]
    if movie not in [1, 2]:
        return 404, {}
    match = items.filter(data__movie=movie)
    if action == "add":
        if match.exists():
            return 400, {}
        save("saved", movie=movie, user=user)
        return 201, {}
    if action == "remove":
        if not match.exists():
            return 404, {}
        match.delete()
        return 204, None
    return 404, {}
