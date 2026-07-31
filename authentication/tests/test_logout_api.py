import pytest
from rest_framework import status


@pytest.mark.django_db
def test_logout_success(
    auth_client,
    refresh_token
):

    response = auth_client.post(
        "/auth/api/v1/logout/",
        {
            "refresh": refresh_token
        }
    )


    assert response.status_code == 205



@pytest.mark.django_db
def test_logout_without_refresh_token(auth_client):

    response = auth_client.post(
        "/auth/api/v1/logout/",
        {}
    )

    assert response.status_code == 400