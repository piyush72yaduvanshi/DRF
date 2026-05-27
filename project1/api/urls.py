from home.views import  PersonAPI, index, login, person
from django.urls import path

urlpatterns = [
    path('index/', index),
    path('person/', person),
    path('login/', login),
    path('person-apiview/', PersonAPI.as_view()),
]
