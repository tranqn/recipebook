# 2. Third-party
from django.contrib import admin

# 3. Local imports
from .models import Recipe


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    """Admin configuration for Recipe."""

    list_display = ['id', 'title', 'author', 'created_at']
    search_fields = ['title', 'author__username']
    list_filter = ['created_at']
