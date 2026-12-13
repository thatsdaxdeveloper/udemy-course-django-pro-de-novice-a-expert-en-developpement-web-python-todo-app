from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, DeleteView, CreateView

from apps.todo.forms import TodoForm
from apps.todo.models import Todo


# Create your views here.
class TodoListView(ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = "todos"


class TodoCreateView(CreateView):
    model = Todo
    form_class = TodoForm
    template_name = 'todo/todo_create.html'
    success_url = reverse_lazy("todo:todo")
    # context_object_name = "form"


class TodoDetailView(DetailView):
    model = Todo
    template_name = 'todo/todo_detail.html'
    context_object_name = "todo"


class TodoDeleteView(DeleteView):
    model = Todo
    template_name = 'todo/todo_confirm_delete.html'
    success_url = reverse_lazy("todo:todo")
    context_object_name = "todo"
