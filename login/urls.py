from django.urls import path
from .views import inicio, login_view, logout_view, register_view

app_name = 'login'

urlpatterns = [
    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
]