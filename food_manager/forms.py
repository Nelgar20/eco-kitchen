from django import forms

from .models import PantryIngredients


class PantryIngredientForm(forms.ModelForm):
    class Meta:
        model = PantryIngredients
        fields = ['name', 'quantity']
