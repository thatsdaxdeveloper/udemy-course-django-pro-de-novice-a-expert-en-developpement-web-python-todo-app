from django.urls import path

from apps.todo.views import TodoListView

app_name = "todo"

urlpatterns = [
    path('', TodoListView.as_view(), name='todo'),
]
