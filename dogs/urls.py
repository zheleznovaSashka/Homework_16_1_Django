from django.urls import path
from . import views

app_name = 'dogs'

urlpatterns = [
    # List views
    path('', views.dog_list, name='dog_list'),
    path('breeds/', views.breed_list, name='breed_list'),

    # Detail views
    path('breed/<int:pk>/', views.breed_detail, name='breed_detail'),
    path('dog/<int:pk>/', views.dog_detail, name='dog_detail'),

    # CRUD for dogs
    path('dog/create/', views.dog_create, name='dog_create'),
    path('dog/<int:pk>/update/', views.dog_update, name='dog_update'),
    path('dog/<int:pk>/delete/', views.dog_delete, name='dog_delete'),
]