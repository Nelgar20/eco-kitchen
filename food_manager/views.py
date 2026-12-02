from django.shortcuts import render, redirect

from .forms import PantryIngredientForm
from .models import PantryIngredients


def pantry_list(request):
    ingredients = request.user.pantry_ingredients.all()
    
    if request.method == 'POST':
        form = PantryIngredientForm(request.POST)
        
        if form.is_valid():
            name = form.cleaned_data['name'].strip().lower()
            quantity = form.cleaned_data['quantity'].strip()
            
            ingredient, created = PantryIngredients.objects.get_or_create(
                user=request.user,
                name=name,
                defaults={'quantity': quantity},
            )
            
            if not created and quantity:
                ingredient.quantity = quantity
                ingredient.save()
            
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