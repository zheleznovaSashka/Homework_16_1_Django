from django.urls import path
from . import views

app_name = 'dogs'

urlpatterns = [
    path('', views.dog_list, name='dog_list'),
    path('breeds/', views.breed_list, name='breed_list'),
    path('breed/<int:pk>/', views.breed_detail, name='breed_detail'),
    path('dog/<int:pk>/', views.dog_detail, name='dog_detail'),
]