from django.urls import path, include
from .views import CreateCheckoutSession, WebHook


# Create a router and register our viewsets with it.


urlpatterns = [
    path("start/", CreateCheckoutSession.as_view(), name="checkout"),
    path("complete/", WebHook.as_view(), name="complete"),
]
