from django.views.generic import ListView, DetailView

from apps.todo.models import Todo


# Create your views here.
class TodoListView(ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = "todos"


class TodoDetailView(DetailView):
    model = Todo
    template_name = 'todo/todo_detail.html'
    context_object_name = "todo"
