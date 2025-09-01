from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('perfil/', views.perfil_view, name='perfil'),
    path('editar/', views.editar_perfil, name='editar_perfil'),
    path('cambiar-password/', views.CambiarPasswordView.as_view(), name='cambiar_password'),
]