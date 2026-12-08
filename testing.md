# Manual testing

| Feature/Test | Expected Outcome | Result |
| --- | --- | --- |
| Name of the site in Navbar | Redirects to homepage | ✅ |
| Navbar links (Logged out) | Home, Recipes, Membership, Register and Login are displayed and redirect to the relevant pages | ✅ |
| Navbar links (Logged in) | Profile and Logout are displayed instead of Register and Login | ✅ |
| Profile page | Displays the user's profile details | ✅ |
| Membership page | Displays the Visitor, Free and Premium cards with the correct buttons | ✅ |
| Upgrade button (Logged out) | Redirects to login | ✅ |
| Upgrade button (Logged in) | Redirects to Stripe Checkout | ✅ |
| Successful payment (Stripe test card) | Displays a thank-you message and activates premium after Stripe confirms | ✅ |
| Upgrade when already premium | Displays "You are already premium" | ✅ |
| Manage subscription (Premium) | Redirects to the Stripe customer portal | ✅ |
| Food Manager (Logged out or not premium) | Access is blocked and the page is not displayed | ✅ |
| Food Manager (Premium) | Displays the Pantry and Shopping list cards | ✅ |
| Add pantry ingredient | Ingredient appears in the pantry list | ✅ |
| Remove pantry ingredient | Ingredient is removed from the list | ✅ |
| Add shopping list item | Item appears in the shopping list | ✅ |
| Remove shopping list item | Item is removed from the list | ✅ |
| Move item to pantry (arrow button) | Item is removed from the shopping list and added to the pantry | ✅ |
| Recipe ingredient comparison (Premium) | Ingredients are split into available, missing and on the list | ✅ |
| Recipe ingredient comparison (Not premium) | Comparison is not displayed | ✅ |
| Add missing ingredients to shopping list | Missing ingredients are added and the number added is shown | ✅ |
| Login Link | Redirects to the login page | ✅ |
| Logout Button | Redirects to the logout confirmation page | ✅ |
| Homepage | Displays the hero image and content correctly | ✅ |
| Recipes page | Displays the search form and a random recipe | ✅ |
| Search by category | Displays recipes from the chosen category | ✅ |
| Search by ingredient | Displays recipes that contain the chosen ingredient | ✅ |
| Click on a recipe | Redirects to the recipe detail page | ✅ |
| Recipe detail page | Displays image, category, area, ingredients and instructions | ✅ |
| Save recipe (Logged out) | Displays "Please log in first" and does not save | ✅ |
| Save recipe (Logged in) | Recipe is saved and a success message is displayed | ✅ |
| Save limit (Free account) | After the limit is reached, a message asks to upgrade to premium and the recipe is not saved | ✅ |
| Save recipes (Premium) | No save limit applies | ✅ |
| Remove a saved recipe | Recipe is removed and a message is displayed | ✅ |
| Toast messages | Success and error messages display at the top right and can be dismissed | ✅ |
| Responsive Design | The site is responsive on multiple devices | ✅ |

# Validation 

## HTML validation using W3C HTML validator
### Home | home.html validation

![image](static/images/home-html-validator.png)

### Recipes | 
Recipe_list.html

![image](static/images/recipe-list-html-validator.png)

Recipe_detail.html

![image](static/images/recipe-detail-validator1.png)
![image](static/images/recipe-detail-validator2.png)

Recipe_saved.html

![image](static/images/saved-recipes-validator1.png)
![image](static/images/saved-recipes-validator.png)


### Profile | 
Delete_account.html

![image](static/images/delete-account-validator.png)

### Membership | Membership.html

![image](static/images/membership-validator.png)


### Food Manager | dashboard.html

![image](static/images/dashboard-validator.png)

## CSS validation W3C CSS validator
Matching background and border colours on button hover and focus are intentional.
![image](static/images/css-validator1.png)
![image](static/images/css-validator2.png)

## JavaScript validation using JSHint
Taosts
![image](static/images//js-toast.png)
Saved_recipes
![image](static/images//js-recipes.png)

## Python validation using PEP8CI link
Settings
![image](static/images/settings.png)
Food Manager | views.py 
![image](static/images/food-manager-views.png)
Membership | views.py
![image](static/images/membership-views.png)
Profile | views.py
![image](static/images/profile-views.png)
Recipes | views.py
![image](static/images/recipes-views.png)
## Lighthouse validation
Homepage
![image](static/images/lighthouse-home.png)
Recipes
![image](static/images/lighthouse-recipe.png)
Food Manager
![image](static/images/lighthouse-food-manager.png)