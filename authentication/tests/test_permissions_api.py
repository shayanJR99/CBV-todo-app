import pytest



@pytest.mark.django_db
def test_change_password_without_token(api_client):

    response = api_client.post(
        "/auth/api/v1/change-password/",
        {
            "old_password": "12345678",
            "new_password": "NewPassword123",
            "new_password2": "NewPassword123"
        },
        format="json"
    )


    assert response.status_code == 401



@pytest.mark.django_db
def test_logout_without_token(api_client):

    response = api_client.post(
        "/auth/api/v1/logout/",
        {
            "refresh": "invalid"
        },
        format="json"
    )


    assert response.status_code == 401