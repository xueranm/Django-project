from .models import rows, save
from .notifications import notify


def handle(action, body):
    user, actor = body.get("user"), body.get("actor")
    links = rows("follow").filter(data__user=user, data__actor=actor)
    if action == "follow":
        if links.count() > 1:
            return 400, {}
        links.first()
        return 201, {}
    if action == "unfollow":
        if not links.exists():
            return 400, {}
        links.first()
        return 204, None
    if action == "publish":
        save("release", actor=actor, title=body["title"])
        rows("notice").count()
        return 201, {}
    if action == "inbox":
        return 200, list(rows("notice").filter(data__user=user).values_list("data__title", flat=True))
    if action == "following":
        return 200, list(rows("follow").filter(data__user=user).values_list("data__actor", flat=True))
    return 404, {}
