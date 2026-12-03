from django.shortcuts import render, redirect, get_object_or_404

from .forms import PantryIngredientForm, ShoppingListForm
from .models import PantryIngredients, ShoppingListItems


def dashboard(request):
    pantry_ingredients = request.user.pantry_ingredients.all()
    shopping_items = request.user.shopping_list.all()
    
    context = {
        'ingredients': pantry_ingredients,
        'items': shopping_items,
        'pantry_form': PantryIngredientForm(auto_id='pantry_%s'),
        'shopping_form': ShoppingListForm(auto_id='shopping_%s'),
    }
    return render(request, 'food_manager/dashboard.html', context)


def pantry_add(request):
    form = PantryIngredientForm(request.POST)

    if form.is_valid():
        name = form.cleaned_data['name'].strip().lower()

        ingredient, created = PantryIngredients.objects.get_or_create(
            user=request.user,
            name=name,
        )

    return redirect('dashboard')


def pantry_remove(request, pk):
    ingredient = get_object_or_404(PantryIngredients, pk=pk, user=request.user)
    ingredient.delete()
    return redirect('dashboard')


def shopping_add(request):
    form = ShoppingListForm(request.POST)

    if form.is_valid():
        name = form.cleaned_data['name'].strip().lower()

        item, created = ShoppingListItems.objects.get_or_create(
            user=request.user,
            name=name,
        )

    return redirect('dashboard')


def shopping_remove(request, pk):
    item = get_object_or_404(ShoppingListItems, pk=pk, user=request.user)
    item.delete()
    return redirect('dashboard')


def from_shop_to_pantry(request, pk):
    item = get_object_or_404(ShoppingListItems, pk=pk, user=request.user)
    
    PantryIngredients.objects.get_or_create(
        user=request.user,
        name=item.name,
    )
    item.delete()
    return redirect('dashboard')