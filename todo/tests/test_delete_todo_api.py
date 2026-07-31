import pytest

from todo.models import Todo


@pytest.mark.django_db
def test_delete_todo(api_client, todo):

    response = api_client.delete(
        f"/todo/api/v1/todo/{todo.id}/"
    )

    assert response.status_code == 204

    assert not Todo.objects.filter(
        id=todo.id
    ).exists()