# Create a function to compare recipes ingredients with pantry items

def extract_ingredient_name(ingredient):
    if isinstance(ingredient, dict):
        return str(ingredient.get('name', ''))
    return str(ingredient)


def get_missing_ingredients(user, recipe_ingredients):
    pantry_ingredients = {
        extract_ingredient_name(ingredient.name)
        for ingredient in user.pantry_ingredients.all()
    }

    available = []
    missing = []

    for recipe_ingredient in recipe_ingredients:
        ingredient = extract_ingredient_name(recipe_ingredient)

        if not ingredient:
            continue

        if ingredient in pantry_ingredients:
            available.append(recipe_ingredient)
        else:
            missing.append(recipe_ingredient)

    return available, missing
