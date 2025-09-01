from django.urls import path
from . import views

app_name = 'messenger'

urlpatterns = [
    path('', views.inbox_view, name='inbox'),
    path('enviar/', views.EnviarMensajeView.as_view(), name='send_message'),
    path('<int:pk>/', views.message_detail_view, name='message_detail'),
    path('enviados/', views.mensajes_enviados_view, name='sent_messages'),
]
