import pytest


@pytest.mark.django_db
class TestMyProfileAPI:


    def test_get_profile(self, auth_client, user):

        response = auth_client.get(
            "/auth/api/v1/me/"
        )

        assert response.status_code == 200

        assert response.data["user"]["email"] == user.email



    def test_update_profile(self, auth_client, user):

        data = {
            "first_name": "Shayan",
            "last_name": "Developer",
            "bio": "Backend developer",
            "phone_number": "09123456789"
        }


        response = auth_client.put(
            "/auth/api/v1/me/",
            data,
            format="json"
        )


        assert response.status_code == 200


        user.profile.refresh_from_db()


        assert user.profile.first_name == "Shayan"
        assert user.profile.last_name == "Developer"



    def test_patch_profile(self, auth_client, user):

        response = auth_client.patch(
            "/auth/api/v1/me/",
            {
                "bio": "Updated bio"
            },
            format="json"
        )


        assert response.status_code == 200


        user.profile.refresh_from_db()

        assert user.profile.bio == "Updated bio"



    def test_profile_without_authentication(self, api_client):

        response = api_client.get(
            "/auth/api/v1/me/"
        )


        assert response.status_code == 401