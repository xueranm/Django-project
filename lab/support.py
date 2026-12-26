from .models import rows, save


def handle(action, body):
    if action == "open":
        if not body["title"].strip():
            return 400, {}
        number = rows("ticket").count() + 1
        save("draft", number=number, title=body["title"])
        return 201, number
    ticket = body["ticket"]
    if not rows("ticket").filter(data__number=ticket).exists():
        return 404, {}
    if action == "reply":
        if not body["text"]:
            return 400, {}
        save("draftReply", ticket=ticket, text=body["text"])
        return 201, {}
    if action == "thread":
        return 200, [r.data["text"] for r in rows("reply").filter(data__ticket=ticket)]
    return 404, {}
