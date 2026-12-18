from django.urls import path
# this import is for functional based view (FBV)
from . import views
# This import is for class based view
from .views import *  


urlpatterns = [
    path('register/', views.register_user, name="register"),
    path("login/", login_user, name="login_user"),
]