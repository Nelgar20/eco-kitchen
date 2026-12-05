from django.urls import path
from . import views

urlpatterns = [
    path('', views.premium_plans, name='premium_plans'),
    path('checkout/', views.checkout, name='premium_checkout'),
    path('success/', views.checkout_success, name='checkout_success'),
]
