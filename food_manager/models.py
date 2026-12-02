from django.db import models
from django.contrib.auth.models import User


class PantryIngredients(models.Model):

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='pantry_ingredients'
    )
    name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50, blank=True)
    created_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'name')
        ordering = ['name']

    def __str__(self):
        return self.name


class ShoppingListItems(models.Model):

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='shopping_list'
    )
    name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50, blank=True)
    is_purchased = models.BooleanField(default=False)
    created_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'name')
        ordering = ['is_purchased', 'name']

    def __str__(self):
        return self.name
