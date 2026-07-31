import pytest
from rest_framework import status


@pytest.mark.django_db
def test_password_reset_request(
    api_client,
    mocker
):

    mocker.patch(
        "authentication.api.v1.views.password_reset.PasswordResetService.request_reset"
    )


    response = api_client.post(
        "/auth/api/v1/password-reset/",
        {
            "email": "test@example.com"
        }
    )


    assert response.status_code == 200
    assert "message" in response.data