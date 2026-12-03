from django.shortcuts import render, redirect, get_object_or_404

from .forms import PantryIngredientForm, ShoppingListForm
from .models import PantryIngredients, ShoppingListItems


def pantry_list(request):
    ingredients = request.user.pantry_ingredients.all()
    
    if request.method == 'POST':
        form = PantryIngredientForm(request.POST)
        
        if form.is_valid():
            name = form.cleaned_data['name'].strip().lower()
            
            ingredient, created = PantryIngredients.objects.get_or_create(
                user=request.user,
                name=name,
            )
            
            return redirect('pantry')
    else:
        form = PantryIngredientForm()
    
    return render(
        request,
        'food_manager/pantry.html', {
            'ingredients': ingredients,
            'form': form
        }
    )


def pantry_remove(request, pk):
    ingredient = get_object_or_404(PantryIngredients, pk=pk, user=request.user)
    ingredient.delete()
    return redirect('pantry')


def shopping_list(request):
    items = request.user.shopping_list.all()
    
    if request.method == 'POST':
        form = ShoppingListForm(request.POST)
        
        if form.is_valid():
            name = form.cleaned_data['name'].strip().lower()
            
            items, created = ShoppingListItems.objects.get_or_create(
                user=request.user,
                name=name,
            )
            
            return redirect('shopping_list')
    else:
        form = ShoppingListItems()
    
    return render(
        request,
        'food_manager/pantry.html', {
            'items': items,
            'form': form
        }
    )
    