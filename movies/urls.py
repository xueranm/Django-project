from django.urls import path
from . import views

urlpatterns = [
    path("api/movies/", views.search),
    path("api/watchlist/", views.watchlist),
    path("api/watchlist/<int:pk>/", views.change),
]
