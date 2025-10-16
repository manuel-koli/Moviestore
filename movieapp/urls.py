from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.index, name='movieapp.index'),
    path('about/', views.about, name='movieapp.about'),
]