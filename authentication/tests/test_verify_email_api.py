import pytest
from rest_framework import status


@pytest.mark.django_db
def test_verify_email(
    api_client,
    mocker
):

    mocker.patch(
        "authentication.api.v1.views.verify_email.EmailVerificationService.verify"
    )


    response = api_client.get(
        "/auth/api/v1/verify-email/123e4567-e89b-12d3-a456-426614174000/"
    )


    assert response.status_code == 200
    assert response.data["message"] == "Email verified successfully."