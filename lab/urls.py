from django.db import transaction
from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import browse, search, social, reviews, watchlist, wallet, workflow, returns, support
from .models import Record

MODULES = {module.__name__.split(".")[-1]: module for module in
           (browse, search, social, reviews, watchlist, wallet, workflow, returns, support)}


@api_view(["POST"])
def dispatch(request, domain, action):
    """DRF parses the JSON. Each command runs as one database transaction."""
    if domain == "fixture" and action == "reset":
        Record.objects.all().delete()
        return Response(status=204)
    if domain not in MODULES:
        return Response(status=404)
    try:
        with transaction.atomic():
            code, data = MODULES[domain].handle(action, request.data.copy())
        return Response(data, status=code)
    except (KeyError, ValueError, TypeError, AttributeError):
        return Response(status=400)


urlpatterns = [path("api/<str:domain>/<str:action>/", dispatch)]
