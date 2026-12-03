from django.urls import path
from . import views

urlpatterns = [
    path('', views.pantry_list, name='pantry'),
    path('shopping-list', views.shopping_list, name='shopping_list'),
    path('<int:pk>/remove', views.pantry_remove, name='pantry_remove'),
]
