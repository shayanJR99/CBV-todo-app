from django.contrib import admin
from django.urls import path
from .views import TodoListView, TodoDetailView , TodoUpdateView

app_name = 'todo'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TodoListView.as_view(), name='todo_list'),
    path('<int:pk>/', TodoDetailView.as_view(), name='todo_detail'),
    path('<int:pk>/edit/', TodoUpdateView.as_view(), name='todo_edit'),
    
]