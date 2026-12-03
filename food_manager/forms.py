from django import forms

from .models import PantryIngredients, ShoppingListItems


class PantryIngredientForm(forms.ModelForm):
    class Meta:
        model = PantryIngredients
        fields = ['name']
        labels = {'name': 'Ingredient'}
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update(
            {'class': 'form-control'}
        )


class ShoppingListForm(forms.ModelForm):
    class Meta:
        model = ShoppingListItems
        fields = ['name']
        labels = {'name': 'Ingredient'}
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update(
            {'class': 'form-control'}
        )
