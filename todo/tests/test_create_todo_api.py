import pytest

from todo.models import Todo


@pytest.mark.django_db
def test_post_todo(api_client, user):

    data = {
        "title": "Test todo",
        "description": "This is a test todo."
    }

    response = api_client.post(
        "/todo/api/v1/todo/",
        data,
        format="json"
    )

    assert response.status_code == 201

    assert Todo.objects.filter(
        title="Test todo"
    ).exists()

    todo = Todo.objects.first()

    assert todo.user == user