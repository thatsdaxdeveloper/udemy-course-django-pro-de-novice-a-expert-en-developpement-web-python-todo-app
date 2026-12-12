from django.urls import path

from apps.todo.views import index

urlpatterns = [
    path('', index, name='index'),
]
