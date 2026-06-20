from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("add", views.add, name="add"),
    path("delete/<int:pk>", views.delete, name="delete"),
    path("update<int:pk>", views.update, name="update"),
    path("registration", views.reg, name="registration"),
    path("login", views.re_login, name="login"),
    path("logout/", views.logout2, name="logout"),
    path("notfount", views.notfound, name="notfount"),
]