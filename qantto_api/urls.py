from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from qantto_api import views
from qantto_api.views import *
from django.conf.urls.static import static
from django.conf import settings

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r"api::analityc.analityc", views.AnalyticViewSet, basename="analytic")
router.register(r"api::lead.lead", views.LeadViewSet, basename="lead")
router.register(r"api::service.service", views.ServiceViewSet, basename="service")
router.register(
    r"api::sub-service.sub-service", views.SubServiceViewSet, basename="subservice"
)
router.register(
    r"api::welcome-page.welcome-page", views.WelcomeViewSet, basename="welcome"
)
router.register(r"section", views.ServiceViewSet, basename="section")
router.register(r"answer", views.ServiceViewSet, basename="answer")


urlpatterns = [
    path("", include(router.urls)),
    path("createuser/", views.UserCreateView.as_view(), name="user-create"),
    path("user/", views.UserAPIView.as_view(), name="user-info"),
    path("login/", views.UserLoginAPIView.as_view(), name="login-user"),
    path("logout/", views.UserLogoutAPIView.as_view(), name="logout-user"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("token/verify/", TokenVerifyView.as_view(), name="token_verify"),
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "schema/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
