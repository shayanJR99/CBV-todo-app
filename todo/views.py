from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from todo.models import Todo

# Create your views here.

class TodoListView(LoginRequiredMixin,ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = 'todos'
    queryset = Todo.objects.all()
    ordering = ['created_at']

class TodoDetailView(LoginRequiredMixin,DetailView):
    model = Todo
    template_name = 'todo/todo_detail.html'
    context_object_name = 'todo'