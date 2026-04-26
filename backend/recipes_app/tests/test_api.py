# 2. Third-party
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient, APITestCase


class RecipeAPITestCaseHappy(APITestCase):
    """Authenticated success scenarios."""

    def setUp(self):
        """Create a user, token and authenticate the test client."""
        self.user = User.objects.create_user(username='cook', password='kitchenpass')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')

    def test_get_recipes_list_returns_200(self):
        """GET /recipes-list/ returns 200 OK for an authenticated user."""
        response = self.client.get('/recipes-list/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_recipe_returns_201(self):
        """Authenticated POST /recipes-list/ creates a recipe and returns 201."""
        payload = {'title': 'Pancakes', 'description': 'Mix and fry.', 'author': self.user.id}
        response = self.client.post('/recipes-list/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class RecipeAPITestCaseUnhappy(APITestCase):
    """Unauthenticated failure scenarios."""

    def setUp(self):
        """Create an anonymous client."""
        self.client = APIClient()

    def test_post_recipe_without_auth_returns_401(self):
        """POST /recipes-list/ without token returns 401."""
        payload = {'title': 'X', 'description': 'Y'}
        response = self.client.post('/recipes-list/', payload)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
