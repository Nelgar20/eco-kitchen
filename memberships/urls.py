from django.urls import path
from . import views

urlpatterns = [
    path('', views.premium_plans, name='premium_plans'),
]
