from django.db import models


class Movie(models.Model):
    """Catalog entry. Django maps this class to a table and adds a primary key."""
    title = models.CharField(max_length=120)
    year = models.IntegerField()


class Entry(models.Model):
    """One saved movie in the demo user's list. Django enforces uniqueness via OneToOneField."""
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE)
