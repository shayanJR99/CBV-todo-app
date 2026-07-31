import pytest
from rest_framework import status


@pytest.mark.django_db
def test_login_success(api_client, user):

    response = api_client.post(
        "/auth/api/v1/login/",
        {
            "email": user.email,
            "password": "StrongPass123"
        }
    )

    assert response.status_code == 200

    assert "access" in response.data
    assert "refresh" in response.data



@pytest.mark.django_db
def test_login_wrong_password(api_client, user):

    response = api_client.post(
        "/auth/api/v1/login/",
        {
            "email": user.email,
            "password": "WrongPassword"
        }
    )


    assert response.status_code == 400