from .models import rows, save
from .notifications import notify


def handle(action, body):
    user, actor = body.get("user"), body.get("actor")
    links = rows("follow").filter(data__user=user, data__actor=actor)
    if action == "follow":
        if links.exists():
            return 400, {}
        save("follow", user=user, actor=actor)
        return 201, {}
    if action == "unfollow":
        if not links.exists():
            return 404, {}
        links.delete()
        return 204, None
    if action == "publish":
        save("release", actor=actor, title=body["title"])
        notify(actor, body["title"])
        return 201, {}
    if action == "inbox":
        return 200, list(rows("notice").filter(data__user=user).values_list("data__title", flat=True))
    if action == "following":
        return 200, list(rows("follow").filter(data__user=user).values_list("data__actor", flat=True))
    return 404, {}
