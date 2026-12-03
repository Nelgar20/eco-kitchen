from django.urls import path
from . import views

urlpatterns = [
    path('', views.pantry_list, name='pantry'),
    path('/<int:pk>/remove', views.pantry_remove, name='pantry_remove'),
]
