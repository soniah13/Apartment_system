from django.urls import path
from . import views


urlpatterns = [

    path('',views.apartment_list_create,name='apartment_list_create'),
    path('<int:pk>/',views.apartment_detail,name='apartment_detail'),
    path('<int:pk>/publish/',views.publish_apartment,name='publish_apartment'),

]