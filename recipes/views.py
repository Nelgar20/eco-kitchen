from django.shortcuts import render
from django.http import Http404, JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.decorators.http import require_POST
from django.views.generic import ListView

from .mealdb_api import mealdb
from .mealdb_api.mealdb import MealDBError
from .models import SavedRecipes
from food_manager.services import get_missing_ingredients
from memberships.premium import user_is_premium, FREE_SAVE_LIMIT


SEARCH_TYPES = {
    'ingredient': mealdb.filter_by_ingredient,
    'category': mealdb.filter_by_category,
    'area': mealdb.filter_by_area,
}


def recipes_list(request):
    """ Display a list of recipes or a random recipe """

    query = request.GET.get('q', '').strip()
    search_by = request.GET.get('by', 'ingredient')
    if search_by not in SEARCH_TYPES:
        search_by = 'ingredient'
    recipes = []
    error = None

    if query:
        try:
            recipes = SEARCH_TYPES[search_by](query)
        except MealDBError:
            error = 'Sorry, something went wrong.'

    try:
        random_recipe = mealdb.get_random_recipe()
    except MealDBError:
        random_recipe = None

    return render(
        request,
        'recipes/recipes_list.html',
        {
            'query': query,
            'recipes': recipes,
            'error': error,
            'random_recipe': random_recipe,
            'search_by': search_by,
        }
    )


def recipe_detail(request, meal_id):
    """Display a detailed recipe from TheMealDB."""

    try:
        recipe = mealdb.get_recipe(meal_id)
    except MealDBError:
        return render(
            request,
            'recipes/recipe_detail.html',
            {
                'error': (
                    'Sorry, we could not load this recipe. '
                    'Please try again.'
                )
            },
            status=503,
        )

    if recipe is None:
        raise Http404('Recipe not found.')

    ingredients = mealdb.get_ingredients(recipe)

    available, missing, on_list = [], [], []
    is_saved = False
    show_comparison = user_is_premium(request.user)

    if request.user.is_authenticated:
        is_saved = SavedRecipes.objects.filter(
            user=request.user,
            mealdb_id=meal_id,
        ).exists()

    if show_comparison:
        available, missing, on_list = get_missing_ingredients(
            user=request.user,
            recipe_ingredients=ingredients,
        )

    from_saved = request.GET.get('from') == 'saved'

    return render(
        request,
        'recipes/recipe_detail.html',
        {
            'recipe': recipe,
            'ingredients': ingredients,
            'available': available,
            'missing': missing,
            'on_list': on_list,
            'is_saved': is_saved,
            'show_comparison': show_comparison,
            'from_saved': from_saved,
        },
    )


@require_POST
def save_recipe(request, meal_id):
    """ User can save a recipe from the Mealdb api and view it offline """
    if not request.user.is_authenticated:
        return JsonResponse(
            {
                'success': False,
                'message': 'Please log in first.'
            },
            status=401
        )

    already_saved = SavedRecipes.objects.filter(
        user=request.user, mealdb_id=meal_id
    ).exists()

    if (not already_saved and not user_is_premium(request.user)
        and SavedRecipes.objects.filter(
            user=request.user).count() >= FREE_SAVE_LIMIT):
        return JsonResponse({
            'success': False,
            'message': f'Free accounts can save up to {FREE_SAVE_LIMIT} '
            'recipes. Upgrade to premium to save more'
        }, status=403)

    try:
        recipe = mealdb.get_recipe(meal_id)
    except MealDBError:
        return JsonResponse(
            {
                'success': False,
                'message': 'Is not possible to save the recipe. '
                'The service is not available at the moment, '
                'try again later'
            },
            status=503,
        )

    if recipe is None:
        return JsonResponse(
            {
                'success': False,
                'message': 'Recipe not found'
            },
            status=404,
        )

    ingredients = mealdb.get_ingredients(recipe)

    saved_recipe, created = SavedRecipes.objects.get_or_create(
        user=request.user,
        mealdb_id=meal_id,
        defaults={
            'title': recipe.get('strMeal', 'Untitled recipe'),
            'img_url': recipe.get('strMealThumb', ''),
            'category': recipe.get('strCategory', '') or '',
            'area': recipe.get('strArea', '') or '',
            'instructions': recipe.get('strInstructions', '') or '',
            'ingredients': ingredients,
        },
    )

    if not created:
        saved_recipe.title = recipe.get('strMeal', saved_recipe.title)
        saved_recipe.img_url = recipe.get('strMealThumb', saved_recipe.img_url)
        saved_recipe.category = recipe.get('strCategory', '') or ''
        saved_recipe.area = recipe.get('strArea', '') or ''
        saved_recipe.instructions = recipe.get('strInstructions', '') or ''
        saved_recipe.ingredients = ingredients
        saved_recipe.save()

    return JsonResponse(
        {
            'success': True,
            'saved': True,
            'message': 'Recipe saved correctly.',
            }
    )


class SavedRecipesView(LoginRequiredMixin, ListView):
    """ Display the recipes saved by the authenticated user """

    model = SavedRecipes
    template_name = 'recipes/saved_recipes.html'
    context_object_name = 'saved_recipes'

    def get_queryset(self):
        return SavedRecipes.objects.filter(user=self.request.user)


@require_POST
def remove_recipe(request, meal_id):
    """ Remove the user's saved recipe """
    if not request.user.is_authenticated:
        return JsonResponse(
            {
                'success': False,
                'message': 'Please log in first.'
                },
            status=401
        )

    SavedRecipes.objects.filter(
        user=request.user,
        mealdb_id=meal_id,
    ).delete()

    return JsonResponse(
        {
            'success': True,
            'saved': False,
            'message': 'The recipe has been removed'
        }
    )
