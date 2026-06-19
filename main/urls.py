from django.urls import path
from main.views import index_view

urlpatterns = [
    path("1/", index_view, name="asosiy")
]