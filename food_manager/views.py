from django.shortcuts import render, redirect, get_object_or_404

from .forms import PantryIngredientForm
from .models import PantryIngredients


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