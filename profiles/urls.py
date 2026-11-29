from django.urls import path
from .views import ProfileView, ProfileEditView

urlpatterns = [
    path('', ProfileView.as_view(), name='profile'),
    path('', ProfileEditView.as_view(), name='profile_edit'),
]
