from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView, UpdateView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from todo.models import Todo
from django.urls import reverse_lazy
from django.shortcuts import redirect   
# Create your views here.

# class TodoListView(LoginRequiredMixin,ListView):
#     model = Todo
#     template_name = 'todo/todo_list.html'
#     context_object_name = 'todos'
#     ordering = ['created_at']
    
    # def get_queryset(self):
    #     return Todo.objects.filter(user=self.request.user).order_by("-created_at")


class TodoListView(LoginRequiredMixin, ListView):

    model = Todo
    template_name = "todo/todo_list.html"
    context_object_name = "todos"
    paginate_by = 8
    def get_queryset(self):
        qs = Todo.objects.filter(user=self.request.user)

        status = self.request.GET.get("status")

        if status == "completed":
            qs = qs.filter(completed=True)
        elif status == "not_completed":
            qs = qs.filter(completed=False)

        return qs.order_by("-created_at")
    def post(self, request, *args, **kwargs):
        title = request.POST.get("title")
        description = request.POST.get("description")

        if title:
            Todo.objects.create(
                user=request.user,
                title=title,
                description=description
            )

        return redirect("todo:todo_list")





class TodoDetailView(LoginRequiredMixin,DetailView):
    model = Todo
    template_name = 'todo/todo_detail.html'
    context_object_name = 'todo'
    
   
   
   
   
    
class TodoUpdateView(LoginRequiredMixin, UpdateView ):

    model = Todo
    fields = ["title", "description", "completed"]

    template_name = "todo/todo_edit.html"

    success_url = reverse_lazy("todo:todo_list")
    
    def get_queryset(self):
            return Todo.objects.filter(user=self.request.user)
    
    

class TodoDeleteView(LoginRequiredMixin, View):

    def post(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk, user=request.user)
        todo.delete()
        return redirect("todo:todo_list")
    
    
class TodoToggleDoneView(LoginRequiredMixin, View):

    def post(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk, user=request.user)

        todo.completed = not todo.completed
        todo.save()

        return redirect("todo:todo_list")