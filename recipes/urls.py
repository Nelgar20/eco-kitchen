from django.urls import path
from . import views
from .views import SavedRecipesView

urlpatterns = [
    path('', views.recipes_list, name='recipes'),
    path('<int:meal_id>/', views.recipe_detail, name='recipe_detail'),
    path('saved/', SavedRecipesView.as_view(), name='saved_recipes'),
    path('saved/<int:meal_id>/save/', views.save_recipe, name='save_recipe'),
    path(
        'saved/<int:meal_id>/remove/',
        views.remove_recipe,
        name='remove_recipe'
    ),

]
