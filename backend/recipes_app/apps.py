# 2. Third-party
from django.apps import AppConfig


class RecipesAppConfig(AppConfig):
    """Configuration for the recipes app."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'recipes_app'
