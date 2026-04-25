# 2. Third-party
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase


class RecipeAPITestCase(APITestCase):
    """Initial happy-path tests for the recipes endpoints."""

    def test_get_recipes_list_returns_200(self):
        """GET /recipes-list/ returns 200 OK."""
        response = self.client.get('/recipes-list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_recipe_returns_201(self):
        """POST /recipes-list/ creates a recipe (author handed in manually)."""
        author = User.objects.create_user(username='cook', password='kitchenpass')
        payload = {'title': 'Pancakes', 'description': 'Mix and fry.', 'author': author.id}
        response = self.client.post('/recipes-list/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
