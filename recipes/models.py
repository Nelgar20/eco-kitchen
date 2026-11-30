from django.db import models
from django.contrib.auth.models import User


class SavedRecipes(models.Model):
    """ A saved recipe from the Mealdb """

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='saved_recipes',
        )
    mealdb_id = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    img_url = models.URLField(max_length=500, blank=True)
    category = models.CharField(max_length=100, blank=True)
    area = models.CharField(max_length=100, blank=True)
    instructions = models.TextField(blank=True)
    ingredients = models.JSONField(default=list, blank=True)
    saved_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'mealdb_id')
        ordering = ['-saved_on']

    def __str__(self):
        return f'{self.user.username} saved {self.title}'
