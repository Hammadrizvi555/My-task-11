from django.urls import path
from . import controllers

urlpatterns = [
    path("register/", controllers.register_controller, name="register"),
    path("login/", controllers.login_controller, name="login"),
    path("logout/", controllers.logout_controller, name="logout"),
    path("me/", controllers.me_controller, name="me"),  # protected route
]
