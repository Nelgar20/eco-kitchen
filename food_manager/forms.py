from django import forms

from .models import PantryItems


class PantryIngredientForm(forms.ModelForm):
    class Meta:
        model = PantryItems
        fields = ['name', 'quantity']
