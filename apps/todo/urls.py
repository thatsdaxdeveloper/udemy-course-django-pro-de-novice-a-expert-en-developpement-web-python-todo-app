from django.urls import path

from apps.todo.views import TodoListView, TodoDetailView

app_name = "todo"

urlpatterns = [
    path('', TodoListView.as_view(), name='todo'),
    path('<int:pk>/', TodoDetailView.as_view(), name='detail'),
]
