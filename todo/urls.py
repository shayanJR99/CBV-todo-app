from django.contrib import admin
from django.urls import path
from .views import TodoListView, TodoDetailView , TodoUpdateView , TodoDeleteView , TodoToggleDoneView

app_name = 'todo'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TodoListView.as_view(), name='todo_list'),
    path('<int:pk>/', TodoDetailView.as_view(), name='todo_detail'),
    path('<int:pk>/edit/', TodoUpdateView.as_view(), name='todo_edit'),
    path("<int:pk>/delete/", TodoDeleteView.as_view(), name="todo_delete"),
        path("todos/<int:pk>/toggle/", TodoToggleDoneView.as_view(), name="todo_toggle"),
]