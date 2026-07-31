import pytest
from rest_framework import status


@pytest.mark.django_db
def test_register_success(api_client, mocker):

    mocker.patch(
        "authentication.api.v1.views.register.RegisterService.execute"
    )

    response = api_client.post(
        "/auth/api/v1/register/",
        {
            "email": "new@example.com",
            "password": "StrongPass123",
            "password1": "StrongPass123"
        }
    )

    assert response.status_code == status.HTTP_201_CREATED
    assert response.data["message"] == "Account created successfully."


@pytest.mark.django_db
def test_register_password_mismatch(api_client):

    response = api_client.post(
        "/auth/api/v1/register/",
        {
            "email": "new@example.com",
            "password": "StrongPass123",
            "password1": "WrongPass123"
        }
    )

    assert response.status_code == 400