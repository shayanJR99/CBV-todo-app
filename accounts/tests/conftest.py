import pytest

from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken


User = get_user_model()


@pytest.fixture
def user(db):

    return User.objects.create_user(
        email="test@test.com",
        password="12345678",
        is_verified=True
    )


@pytest.fixture
def api_client():

    return APIClient()


@pytest.fixture
def auth_client(user):

    refresh = RefreshToken.for_user(user)

    client = APIClient()

    client.credentials(
        HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
    )

    return client