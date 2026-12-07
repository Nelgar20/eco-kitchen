from django.urls import path
from . import views
from .webhooks import webhook

urlpatterns = [
    path('', views.premium_plans, name='premium_plans'),
    path('checkout/', views.checkout, name='premium_checkout'),
    path('success/', views.checkout_success, name='checkout_success'),
    path('portal/', views.portal, name='premium_portal'),
    path('wh/', webhook, name='webhook'),
]
