# Create a function to compare recipes ingredients with pantry items

def extract_ingredient_name(ingredient):
    if isinstance(ingredient, dict):
        return str(ingredient.get('name', ''))
    return str(ingredient)


def clear_ingredient(ingredient):
    return extract_ingredient_name(ingredient).lower().strip()


def get_missing_ingredients(user, recipe_ingredients):
    pantry_ingredients = {
        clear_ingredient(ingredient.name)
        for ingredient in user.pantry_ingredients.all()
    }

    shopping_ingredients = {
        clear_ingredient(ingredient.name)
        for ingredient in user.shopping_list.all()
    }

    available = []
    missing = []
    on_list = []

    for recipe_ingredient in recipe_ingredients:
        ingredient = clear_ingredient(recipe_ingredient)

        if not ingredient:
            continue

        if ingredient in pantry_ingredients:
            available.append(recipe_ingredient)

        elif ingredient in shopping_ingredients:
            on_list.append(recipe_ingredient)

        else:
            missing.append(recipe_ingredient)

    return available, missing, on_list
