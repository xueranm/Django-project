from django.db import models


class Record(models.Model):
    """Store a domain document. Django supplies JSON conversion and an ordered primary key."""
    kind = models.CharField(max_length=30, db_index=True)
    data = models.JSONField()


def rows(kind):
    return Record.objects.filter(kind=kind).order_by("id")


def save(kind, **data):
    return Record.objects.create(kind=kind, data=data)
