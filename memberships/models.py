from django.contrib.auth.models import User
from django.db import models


class Membership(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='membership'
    )
    stripe_customer_id = models.CharField(
        max_length=100, blank=True, db_index=True
    )
    stripe_subscription_id = models.CharField(
        max_length=100, blank=True, db_index=True
    )
    status = models.CharField(max_length=30, blank=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username}:{self.status or 'free'}'
