from django.urls import path
from .views import user_login , user_logout , user_signup , user_delete , change_password , reset_password_request , reset_password

urlpatterns = [
    path("user-signup/" , user_signup , name = "signup"),
    path("user-login/" , user_login , name = "login"),
    path("user-logout/" , user_logout , name = "logout"),
    path("user-delete/" , user_delete , name = "user-delete"),
    path("change-password/" , change_password , name = "change-password"),
    path("reset-password-request/" , reset_password_request , name = "reset-password-request"),
    path("reset-password/<uuid:uuid>/<str:token>/" , reset_password , name = "reset-password"),
]
