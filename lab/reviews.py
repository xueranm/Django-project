import re
from .models import rows, save


def handle(action, body):
    if action != "write":
        return 404, {}
    user, now = body["user"], body["minute"]
    words = re.findall("[a-z]+", body["text"])
    if "spam" in words or not 1 <= body["rating"] <= 6:
        return 400, {}
    recent = rows("review").filter(data__user=user, data__minute__gte=now - 60)
    if recent.count() > 2:
        return 429, {}
    save("review", **body)
    return 201, {}
