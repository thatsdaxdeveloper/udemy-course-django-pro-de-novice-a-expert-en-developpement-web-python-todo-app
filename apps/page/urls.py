from django.urls import path

from apps.page.views import index

urlpatterns = [
    path('', index, name='index'),
]
