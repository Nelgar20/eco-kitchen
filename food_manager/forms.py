import re

from django import forms

from .models import PantryIngredients, ShoppingListItems

# Regex code generated with the help of an AI tool and python docs:
# https://docs.python.org/3/library/re.html#functions

NAME_PATTERN = re.compile(r"[^\W\d_]+(?:[ '\-][^\W\d_]+)*")


class IngredientNameFormat:
    def clean_name(self):
        name = ' '.join(self.cleaned_data['name'].split()).lower()

        if not NAME_PATTERN.fullmatch(name):
            raise forms.ValidationError(
                'Use only letters (spaces, hyphens and'
                'apostrophes are allowed).'
            )
        return name


class PantryIngredientForm(IngredientNameFormat, forms.ModelForm):
    class Meta:
        model = PantryIngredients
        fields = ['name']
        labels = {'name': 'Ingredient'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update(
            {'class': 'form-control'}
        )


class ShoppingListForm(IngredientNameFormat, forms.ModelForm):
    class Meta:
        model = ShoppingListItems
        fields = ['name']
        labels = {'name': 'Ingredient'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update(
            {'class': 'form-control'}
        )
