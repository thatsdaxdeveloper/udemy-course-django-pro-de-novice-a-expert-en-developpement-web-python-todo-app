from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView

from apps.todo.forms import TodoForm
from apps.todo.models import Todo


# Create your views here.
class TodoListView(ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = "todos"

    def get_queryset(self):
        return Todo.objects.order_by("-completed", "title")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_todos"] = Todo.objects.count()
        context["completed_todos"] = Todo.objects.filter(completed=True).count()
        return context


class TodoCreateView(CreateView):
    model = Todo
    form_class = TodoForm
    template_name = 'todo/todo_create.html'
    success_url = reverse_lazy("todo:todo")


class TodoDetailView(DetailView):
    model = Todo
    template_name = 'todo/todo_detail.html'
    context_object_name = "todo"


class TodoDeleteView(DeleteView):
    model = Todo
    template_name = 'todo/todo_confirm_delete.html'
    success_url = reverse_lazy("todo:todo")
    context_object_name = "todo"


class TodoUpdateView(UpdateView):
    model = Todo
    form_class = TodoForm
    template_name = 'todo/todo_update.html'
    success_url = reverse_lazy("todo:todo")
    context_object_name = "todo"

    def get_success_url(self):
        return reverse_lazy('todo:detail', kwargs={'pk': self.object.pk})


@require_POST
def toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    return redirect('todo:todo')
