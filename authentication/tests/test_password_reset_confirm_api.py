import pytest

from django.utils import timezone
from datetime import timedelta

from authentication.models import PasswordResetToken



@pytest.mark.django_db
class TestPasswordResetConfirmAPI:


    def test_password_reset_confirm_success(
        self,
        api_client,
        user
    ):

        token = PasswordResetToken.objects.create(
            user=user,
            expires_at=timezone.now() + timedelta(hours=1)
        )


        response = api_client.post(
            "/auth/api/v1/password-reset-confirm/",
            {
                "token": str(token.token),
                "new_password": "NewPassword123",
                "new_password2": "NewPassword123"
            },
            format="json"
        )


        assert response.status_code == 200


        user.refresh_from_db()


        assert user.check_password(
            "NewPassword123"
        )



    def test_password_reset_invalid_token(
        self,
        api_client
    ):


        response = api_client.post(
            "/auth/api/v1/password-reset-confirm/",
            {
                "token": "11111111-1111-1111-1111-111111111111",
                "new_password": "NewPassword123",
                "new_password2": "NewPassword123"
            },
            format="json"
        )


        assert response.status_code == 400