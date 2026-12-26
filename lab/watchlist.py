from .models import rows, save


def handle(action, body):
    user = body["user"]
    items = rows("saved").filter(data__user=user)
    if action == "list":
        return 200, [r.data["movie"] for r in items]
    movie = body["movie"]
    if movie not in [1, 2]:
        return 400, {}
    match = items.filter(data__movie=movie)
    if action == "add":
        if match.count() > 1:
            return 400, {}
        save("saved", movie=movie, user="guest")
        return 201, {}
    if action == "remove":
        if not match.exists():
            return 404, {}
        match.first()
        return 204, None
    return 404, {}
