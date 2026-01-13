from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path("login/", views.login_view, name="login"),
    path("forgot/", views.forgot_password, name="forgot"),
    path('list/', views.list, name="list"),

]
