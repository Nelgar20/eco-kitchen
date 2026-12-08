from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('pantry/add/', views.pantry_add, name='pantry_add'),
    path('pantry/<int:pk>/remove/', views.pantry_remove, name='pantry_remove'),
    path('shopping-list/add/', views.shopping_add, name='shopping_add'),
    path(
        'shopping/<int:pk>/remove/',
        views.shopping_remove,
        name='shopping_remove'),
    path(
        'shopping/<int:pk>/move/',
        views.from_shop_to_pantry,
        name='shopping_move'),
    path(
        'shopping/<int:meal_id>/add-missing/',
        views.add_missing_ingredient,
        name='add_missing'),
]
