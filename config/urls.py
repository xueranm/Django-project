from django.urls import include, path

# Strip the shared prefix before matching the app's URL patterns.
urlpatterns = [path("api/", include("orders.urls"))]
