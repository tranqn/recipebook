# 2. Third-party
from rest_framework import status
from rest_framework.test import APITestCase


class RecipeAPITestCase(APITestCase):
    """First failing test — endpoint does not exist yet (TDD red phase)."""

    def test_get_recipes_list_returns_200(self):
        """GET /recipes-list/ should return 200 OK."""
        response = self.client.get('/recipes-list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
