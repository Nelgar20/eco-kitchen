import logging
import stripe
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, UpdateView
from django.views.decorators.http import require_http_methods

from .forms import UserProfileForm
from .models import UserProfile


logger = logging.getLogger(__name__)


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


@login_required
@require_http_methods(['GET', 'POST'])
def delete_account(request):
    """ Ask for confirmation and after that delete the user and its data """

    if request.method == 'POST':
        user = request.user
        membership = getattr(user, 'membership', None)

        if (membership and membership.stripe_subscription_id
                and membership.status not in
                ('', 'canceled', 'incomplete_expired')):
            try:
                client = stripe.StripeClient(settings.STRIPE_SECRET_KEY)
                client.v1.subscriptions.cancel(
                    membership.stripe_subscription_id
                )
            except stripe.StripeError:
                logger.exception('Could not cancel subscription on delete')
                messages.error(
                    request,
                    'Your account is not deleted because we '
                    'could not cancel your subscription. '
                    'Please try again later.'
                    )
                return redirect('profile')

        logout(request)
        user.delete()
        messages.success(request, 'Your account has been deleted')
        return redirect('home')
    return render(request, 'profiles/delete_account.html')
