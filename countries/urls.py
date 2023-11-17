from django.urls import path
from . import views

urlpatterns = [
    path('', views.countries),
    path('india/', views.ind),
    path('canada/', views.can),
]
