import pytest
from rest_framework import status


@pytest.mark.django_db
def test_change_password(auth_client):

    response = auth_client.post(
        "/auth/api/v1/change-password/",
        {
            "old_password": "StrongPass123",
            "new_password": "NewStrong123",
            "new_password2": "NewStrong123",
        },
    )

    assert response.status_code == 200
    assert response.data["message"] == "Password changed successfully."


@pytest.mark.django_db
def test_change_password_wrong_old_password(auth_client):

    response = auth_client.post(
        "/auth/api/v1/change-password/",
        {
            "old_password": "Wrong",
            "new_password": "NewStrong123",
            "new_password2": "NewStrong123",
        },
    )

    assert response.status_code == 400
