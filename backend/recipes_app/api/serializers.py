# 2. Third-party
from rest_framework import serializers

# 3. Local imports
from ..models import Recipe


class RecipeSerializer(serializers.ModelSerializer):
    """Serializer for the Recipe model."""

    class Meta:
        model = Recipe
        fields = ['id', 'title', 'description', 'created_at', 'author']
        read_only_fields = ['id', 'created_at']
