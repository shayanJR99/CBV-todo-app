import pytest



@pytest.mark.django_db
class TestResendVerificationAPI:


    def test_resend_verification_success(
        self,
        api_client,
        unverified_user,
        mocker
    ):

        mocker.patch(
            "authentication.services.verify_email.EmailService.send_verification_email"
        )


        response = api_client.post(
            "/auth/api/v1/resend-verification/",
            {
                "email": unverified_user.email
            },
            format="json"
        )


        assert response.status_code == 200



    def test_resend_verified_email(
        self,
        api_client,
        user
    ):

        response = api_client.post(
            "/auth/api/v1/resend-verification/",
            {
                "email": user.email
            },
            format="json"
        )


        assert response.status_code == 400