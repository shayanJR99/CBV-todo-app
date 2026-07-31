import pytest


@pytest.mark.django_db
def test_put_todo(api_client, todo):

    data = {
        "title": "Updated Todo",
        "description": "Updated description",
        "completed": True,
    }

    response = api_client.put(
        f"/todo/api/v1/todo/{todo.id}/",
        data,
        format="json"
    )

    assert response.status_code == 200

    todo.refresh_from_db()

    assert todo.title == "Updated Todo"
    assert todo.description == "Updated description"
    assert todo.completed is True



@pytest.mark.django_db
def test_patch_todo(api_client, todo):

    data = {
        "title": "Patched Todo"
    }

    response = api_client.patch(
        f"/todo/api/v1/todo/{todo.id}/",
        data,
        format="json"
    )

    assert response.status_code == 200

    todo.refresh_from_db()

    assert todo.title == "Patched Todo"
    assert todo.description == "This is a test todo."
    assert todo.completed is False