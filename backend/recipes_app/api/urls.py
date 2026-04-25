# 2. Third-party
from django.urls import path

# 3. Local imports
from .views import RecipeViewSet

recipe_list = RecipeViewSet.as_view({'get': 'list', 'post': 'create'})

urlpatterns = [
    path('recipes-list/', recipe_list, name='recipes-list'),
]
