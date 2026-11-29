from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView, UpdateView

from .forms import UserProfileForm
from .models import UserProfile


class ProfileView(LoginRequiredMixin, TemplateView):
    """ A view that can only display a logged-in user's profile"""

    template_name = 'profiles/profile.html'


class ProfileEditView(LoginRequiredMixin, UpdateView):
    """ A view that allow the user to change the name shown """

    model = UserProfile
    form_class = UserProfileForm
    template_name = 'profiles/profile_edit.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user.profile

    def form_valid(self, form):
        messages.success(self.request, 'Profile Updated')
        return super().form_valid(form)
