# 2. Third-party
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

# 3. Local imports
from ..models import Recipe
from .serializers import RecipeSerializer


class RecipeViewSet(ModelViewSet):
    """ViewSet handling list, create, retrieve, update and delete for recipes."""

    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = [IsAuthenticated]
