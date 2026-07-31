import pytest


@pytest.mark.django_db
def test_get_todo_detail(api_client, todo):

    response = api_client.get(
        f"/todo/api/v1/todo/{todo.id}/"
    )

    assert response.status_code == 200

    assert response.data["title"] == todo.title
    assert response.data["description"] == todo.description



@pytest.mark.django_db
def test_get_todo_list(api_client, todo):

    response = api_client.get(
        "/todo/api/v1/todo/"
    )

    assert response.status_code == 200

    assert len(response.data) == 1