from django.http import HttpResponse
from django.conf import settings
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

from .webhook_handler import StripeWH_Handler

import stripe
import json


@require_POST
@csrf_exempt
def webhook(request):
    """ Listen for webhooks from Stripe """
    wh_secret = settings.STRIPE_WEBHOOK_SECRET
    
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE', '')
    
    try:
        stripe.Webhook.construct_event(payload, sig_header, wh_secret)
    except ValueError:
        return HttpResponse(status=400)
    except Exception as e:
        return HttpResponse(content=e, status=400)
    
    event = json.loads(payload)
    
    handler = StripeWH_Handler(request)
    
    event_map = {
        'checkout.session.completed': handler.handle_checkout_completed,
        'customer.subscription.created': handler.handle_subscription_changed,
        'customer.subscription.updated': handler.handle_subscription_changed,
        'customer.subscription.deleted': handler.handle_subscription_changed,
        'invoice.payment_failed': handler.handle_payment_failed,
    }
    
    event_type = event['type']
    event_handler = event_map.get(event_type, handler.handle_event)
    
    return event_handler(event)