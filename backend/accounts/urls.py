from django.contrib.auth.views import LogoutView
from django.urls import path

from .views import (
    GroupCreateView,
    GroupListView,
    GroupUpdateView,
    ProfileView,
    RegisterView,
    UserCreateView,
    UserDeactivateView,
    UserListView,
    UserUpdateView,
    login_view,
)

app_name = "accounts"

urlpatterns = [
    # Autenticación
    path("login/", login_view, name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", RegisterView.as_view(), name="register"),

    # Usuarios
    path("users/", UserListView.as_view(), name="user_list"),
    path("users/create/", UserCreateView.as_view(), name="user_create"),
    path("users/<int:pk>/edit/", UserUpdateView.as_view(), name="user_update"),
    path(
        "users/<int:pk>/deactivate/",
        UserDeactivateView.as_view(),
        name="user_deactivate",
    ),

    # Roles
    path("groups/", GroupListView.as_view(), name="group_list"),
    path("groups/create/", GroupCreateView.as_view(), name="group_create"),
    path("groups/<int:pk>/edit/", GroupUpdateView.as_view(), name="group_update"),

    # Perfil
    path("profile/", ProfileView.as_view(), name="profile"),
]