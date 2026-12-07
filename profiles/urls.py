from django.urls import path
from .views import ProfileView, ProfileEditView, delete_account

urlpatterns = [
    path('', ProfileView.as_view(), name='profile'),
    path('edit/', ProfileEditView.as_view(), name='profile_edit'),
    path('delete/', delete_account, name='delete_account'),
]
