from django.urls import path
from . import views

urlpatterns = [
 path('', views.index, name='moviesBG.index'),
 path('<int:id>/', views.show, name='moviesBG.show'),
 path('<int:id>/review/create/', views.create_review, name='moviesBG.create_review'),
 path('<int:id>/review/<int:review_id>/edit/', views.edit_review, name='moviesBG.edit_review'),
 path('<int:id>/review/<int:review_id>/delete/',
 views.delete_review, name='moviesBG.delete_review'),
 ]