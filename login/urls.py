from django.urls import path
from .views import inicio

urlpatterns = [
    path('', inicio, name='inicio'),
    # Add other paths as needed
]