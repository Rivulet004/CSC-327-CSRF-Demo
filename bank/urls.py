from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),


    path("transfer-insecure/", views.transfer_insecure, name="transfer_insecure"),
    path("transfer-secure/", views.transfer_secure, name="transfer_secure"),
]
