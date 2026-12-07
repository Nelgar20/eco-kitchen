from django.http import HttpResponse
from django.conf import settings

from .models import Membership

import stripe


class StripeWH_Handler:
    
    def __init__(self, request):
        self.request = request
        
    def handle_event(self, event):
        """ handle generic/unknown/unexpected webhook event """
        
        return HttpResponse(
            content=f'Unhandled webhook received: {event["type"]}',
            status=200
        )
    
    def handle_checkout_completed(self, event):
        """ Handle the checkout.session.completed webhook from Stripe """
        
        session = event['data']['object']
        user_id = session.get('client_reference_id')
        subscription_id = session.get('subscription')
        
        print('WH session:', user_id, subscription_id)
        
        if not user_id or not subscription_id:
            return HttpResponse(
                content=f'Webhook received: {event["type"]} | Nothing to do',
                status=200
            )
        
        client = stripe.StripeClient(settings.STRIPE_SECRET_KEY)
        subscription = client.v1.subscriptions.retrieve(subscription_id)
        
        membership, created = Membership.objects.get_or_create(
            user_id=int(user_id)
        )
        membership.stripe_customer_id = session.get('customer') or ''
        membership.stripe_subscription_id = subscription.id
        membership.status = subscription.status
        membership.save()
        
        return HttpResponse(
            content=f'Webhook received: {event["type"]} | SUCCESS: '
            'Membership saved',
            status=200
        )
    
    def handle_subscription_changed(self, event):
        """ Handle subscription created, updated or deleted webhooks """
        
        subscription = event['data']['object']
        
        Membership.objects.filter(
            stripe_subscription_id=subscription['id']
        ).update(status=subscription['status'])
        
        return HttpResponse(
            content=f'Webhook received: {event["type"]} | SUCCESS: '
            f'Status is {subscription["status"]}',
            status=200
        )
    
    def handle_payment_failed(self, event):
        """ Handle the invoice.payment_failed webhook from Stripe """
        
        return HttpResponse(
            content=f'Webhook received: {event["type"]}',
            status=200
        )