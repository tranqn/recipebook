# 2. Third-party
from django.urls import path

# 3. Local imports
from .views import RecipeViewSet

recipe_list = RecipeViewSet.as_view({'get': 'list', 'post': 'create'})
recipe_detail = RecipeViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy',
})

urlpatterns = [
    path('recipes-list/', recipe_list, name='recipes-list'),
    path('recipes-detail/<int:pk>/', recipe_detail, name='recipes-detail'),
]
