# Create a function to compare recipes ingredients with pantry items

def standard_ingredient(ingredient):
    return ingredient.lower().strip()


def get_missing_ingredients(user, recipe_ingredients):
    pantry_ingredients = {
        standard_ingredient(ingredient.name)
        for ingredient in user.pantry_ingredients.all()
    }

    available = []
    missing = []

    for recipe_ingredient in recipe_ingredients:
        ingredient = standard_ingredient(recipe_ingredient)

        if not ingredient:
            continue

        if ingredient in pantry_ingredients:
            available.append(recipe_ingredient)
        else:
            missing.append(recipe_ingredient)

    return available, missing
