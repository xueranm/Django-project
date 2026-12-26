from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Movie, Entry


class Filters(serializers.Serializer):
    """Parse query strings. DRF converts years to integers before cross-field validation."""
    q = serializers.CharField(default="", allow_blank=True)
    min_year = serializers.IntegerField(default=0, min_value=0, max_value=9999)
    max_year = serializers.IntegerField(default=9999, min_value=0, max_value=9999)

    def validate(self, data):
        if data["min_year"] > data["max_year"]:
            raise serializers.ValidationError("Invalid range")
        return data


@api_view(["GET"])
def search(request):
    params = Filters(data=request.query_params)
    params.is_valid(raise_exception=True)
    args = params.validated_data
    rows = Movie.objects.filter(title__icontains=args["q"].strip(),
                                year__gte=args["min_year"], year__lte=args["max_year"])
    return Response(list(rows.order_by("id").values("id", "title", "year")))


@api_view(["GET"])
def watchlist(request):
    # Read from the database on every request so the UI reflects committed changes.
    return Response(list(Entry.objects.order_by("movie_id").values_list("movie_id", flat=True)))


@api_view(["POST", "DELETE"])
def change(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == "DELETE":
        get_object_or_404(Entry, movie=movie).delete()
        return Response(status=204)
    entry, created = Entry.objects.get_or_create(movie=movie)
    return Response(status=201 if created else 409)
