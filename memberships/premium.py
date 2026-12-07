from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

from .models import Membership

# Max number of recipes that a non premium, logged in, user can save.
# Status:
# Active = premium running
# Billing:
# Past due= a renewal payment is failed and stripe will retry it
# Unpaid = the retries failed and subscription is on hold

FREE_SAVE_LIMIT = 3
PREMIUM_STATUS = ('active',)
BILLING_ISSUE_STATUS = ('past_due', 'unpaid')


def user_is_premium(user):
    """ Return True if the user paid. """
    
    if not user.is_authenticated:
        return False
    return Membership.objects.filter(
        user=user, status__in=PREMIUM_STATUS
    ).exists()


def premium_required(view):
    """ Decorator that enable to open the view only if premium """
    
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not user_is_premium(request.user):
            messages.info(request, 'Upgrade to premium to use this feature.')
            return redirect('premium_plans')
        return view(request, *args, **kwargs)
    return login_required(wrapper)
