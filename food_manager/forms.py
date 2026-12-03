from django import forms

from .models import PantryIngredients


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
