from django.urls import path

from apps.todo.views import TodoListView, TodoDetailView, TodoDeleteView, TodoCreateView, TodoUpdateView, toggle

app_name = "todo"

urlpatterns = [
    path('', TodoListView.as_view(), name='todo'),
    path('create/', TodoCreateView.as_view(), name='create'),
    path('<int:pk>/', TodoDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', TodoUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', TodoDeleteView.as_view(), name='delete'),
    path('<int:pk>/toggle/', toggle, name='toggle'),
]
