from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.pets),
    path('dog/', views.dog),
    path('cat/', views.cat),
]
