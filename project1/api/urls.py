from home.views import  PersonAPI, RegisterAPI, index, login, person, PeopleViewSet, LoginAPI
from django.urls import include, path

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'people', PeopleViewSet, basename='people')
urlpatterns = router.urls

urlpatterns = [
    path('people/',include(router.urls)),
    path('register/', RegisterAPI.as_view()),
    path('login-api/', LoginAPI.as_view()),
    path('index/', index),
    path('person/', person),
    path('login/', login),
    path('person-apiview/', PersonAPI.as_view()),
]
