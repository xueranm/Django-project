from .models import rows, save


def notify(actor, title):
    """Create inbox records inside the publishing transaction, without external delivery."""
    for link in rows("follow").filter(data__actor=actor):
        save("notice", user=link.data["user"], title=title)
