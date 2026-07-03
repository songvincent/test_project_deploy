from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import GroupViewSet, PermissionViewSet, UserViewSet, login_view, logout_view, me


router = DefaultRouter()
router.register("users", UserViewSet)
router.register("groups", GroupViewSet)
router.register("permissions", PermissionViewSet)

urlpatterns = [
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("me/", me, name="me"),
    path("", include(router.urls)),
]
