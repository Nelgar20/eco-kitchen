from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

from memberships.context_processor import user_is_premium
from recipes.mealdb_api import mealdb
from recipes.mealdb_api.mealdb import MealDBError

from .forms import PantryIngredientForm, ShoppingListForm
from .models import PantryIngredients, ShoppingListItems
from .services import get_missing_ingredients, clear_ingredient


@login_required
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


@login_required
@require_POST
def pantry_add(request):
    form = PantryIngredientForm(request.POST)

    if form.is_valid():
        PantryIngredients.objects.get_or_create(
            user=request.user,
            name=form.cleaned_data['name'],
        )
    else:
        for error in form.errors.get('name', []):
            messages.error(request, error)

    return redirect('dashboard')


@login_required
@require_POST
def pantry_remove(request, pk):
    ingredient = get_object_or_404(PantryIngredients, pk=pk, user=request.user)
    ingredient.delete()
    return redirect('dashboard')


@login_required
@require_POST
def shopping_add(request):
    form = ShoppingListForm(request.POST)

    if form.is_valid():
        ShoppingListItems.objects.get_or_create(
            user=request.user,
            name=form.cleaned_data['name'],
        )
    else:
        for error in form.errors.get('name', []):
            messages.error(request, error)

    return redirect('dashboard')


@login_required
@require_POST
def shopping_remove(request, pk):
    item = get_object_or_404(ShoppingListItems, pk=pk, user=request.user)
    item.delete()
    return redirect('dashboard')


@login_required
@require_POST
def from_shop_to_pantry(request, pk):
    item = get_object_or_404(ShoppingListItems, pk=pk, user=request.user)

    PantryIngredients.objects.get_or_create(
        user=request.user,
        name=item.name,
    )
    item.delete()
    return redirect('dashboard')


@login_required
@require_POST
def add_missing_ingredient(request, meal_id):
    try:
        recipe = mealdb.get_recipe(meal_id)
    except MealDBError:
        messages.error(request, 'The recipe cannot be loaded. Try again later.')
        return redirect('recipe_detail', meal_id=meal_id)

    if recipe is None:
        raise Http404('Recipe not found')

    ingredients = mealdb.get_ingredients(recipe)
    _, missing, _ = get_missing_ingredients(request.user, ingredients)

    item = 0
    for ingredient in missing:
        _, created = ShoppingListItems.objects.get_or_create(
            user=request.user,
            name=clear_ingredient(ingredient),
        )
        if created:
            item += 1

    messages.success(request, f'{item} added to your shopping list. ')
    return redirect('recipe_detail', meal_id=meal_id)
