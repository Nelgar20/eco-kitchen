import logging
import stripe
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.urls import reverse
from django.views.decorators.http import require_POST

from .models import Membership
from .premium import user_is_premium, BILLING_ISSUE_STATUS

logger = logging.getLogger(__name__)


def premium_plans(request):
    """ Render the premium plan's template """

    return render(request, 'memberships/premium_plans.html')


@require_POST
@login_required
def checkout(request):
    """ Send the user to stripe for payment """

    if user_is_premium(request.user):
        messages.info(request, 'You are already premium')
        return redirect('premium_plans')
    
    membership, created = Membership.objects.get_or_create(user=request.user)
    
    if membership.status in BILLING_ISSUE_STATUS:
        messages.warning(
            request,
            'Your last payment failed. Please update your payment '
            'method instead of starting a new subscription.'
        )
        return redirect('premium_plans')

    client = stripe.StripeClient(settings.STRIPE_SECRET_KEY)

    params = {
        'mode': 'subscription',
        'line_items': [{'price': settings.STRIPE_PRICE_ID, 'quantity': 1}],
        'client_reference_id': str(request.user.pk),
        'success_url': request.build_absolute_uri(
            reverse('checkout_success')),
        'cancel_url': request.build_absolute_uri(
            reverse('premium_plans')),
    }

    if membership.stripe_customer_id:
        params['customer'] = membership.stripe_customer_id
    elif request.user.email:
        params['customer_email'] = request.user.email

    try:
        session = client.v1.checkout.sessions.create(params=params)
    except Exception:
        logger.exception('Stripe checkout has failed')
        messages.error(request, 'Sorry, the page is not available. '
                       'Try again later')
        return redirect('premium_plans')

    return redirect(session.url)


@login_required
def checkout_success(request):
    """ The user get redirect from Stripe, waiting for webhook """

    messages.success(request,
                     'Thank you. As soon as Stripe confirms the payment, '
                     'you will be able to use the premium features')
    return redirect('premium_plans')


@require_POST
@login_required
def portal(request):
    """ Let the user manage or cancel the subscription on stripe """

    membership = Membership.objects.filter(user=request.user).first()

    if not membership or not membership.stripe_customer_id:
        messages.error(request, 'No subscription found.')
        return redirect('premium_plans')

    client = stripe.StripeClient(settings.STRIPE_SECRET_KEY)

    try:
        session = client.v1.billing_portal.sessions.create(params={
            'customer': membership.stripe_customer_id,
            'return_url': request.build_absolute_uri(
                reverse('premium_plans')
            ),
        })
    except Exception:
        messages.error(request, 'Sorry, the page is not available. '
                       'Try again later')
        return redirect('premium_plans')
    return redirect(session.url)
