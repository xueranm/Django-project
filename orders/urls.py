from django.urls import path
from . import views

urlpatterns = [
    path("orders/", views.collection),
    path("orders/<int:pk>/", views.detail),
]
