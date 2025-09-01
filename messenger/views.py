from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DetailView
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import Http404
from .models import Mensaje
from .forms import MensajeForm


class EnviarMensajeView(LoginRequiredMixin, CreateView):
    """Vista basada en clase para enviar un nuevo mensaje"""
    model = Mensaje
    form_class = MensajeForm
    template_name = 'messenger/message_form.html'
    success_url = reverse_lazy('messenger:inbox')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.remitente = self.request.user
        messages.success(self.request, '¡Mensaje enviado correctamente!')
        return super().form_valid(form)


@login_required
def inbox_view(request):
    """Vista para mostrar la bandeja de entrada del usuario"""
    mensajes_recibidos = Mensaje.objects.filter(
        destinatario=request.user
    ).select_related('remitente')
    
    # Contar mensajes no leídos
    mensajes_no_leidos = mensajes_recibidos.filter(leido=False).count()
    
    context = {
        'mensajes': mensajes_recibidos,
        'mensajes_no_leidos': mensajes_no_leidos,
    }
    return render(request, 'messenger/inbox.html', context)


@login_required
def message_detail_view(request, pk):
    """Vista para ver el detalle de un mensaje"""
    mensaje = get_object_or_404(Mensaje, pk=pk)
    
    # Solo el destinatario puede ver el mensaje
    if mensaje.destinatario != request.user:
        raise Http404("No tienes permiso para ver este mensaje.")
    
    # Marcar como leído si no estaba leído
    if not mensaje.leido:
        mensaje.marcar_como_leido()
    
    context = {
        'mensaje': mensaje,
    }
    return render(request, 'messenger/message_detail.html', context)


@login_required
def mensajes_enviados_view(request):
    """Vista para mostrar los mensajes enviados por el usuario"""
    mensajes_enviados = Mensaje.objects.filter(
        remitente=request.user
    ).select_related('destinatario')
    
    context = {
        'mensajes': mensajes_enviados,
    }
    return render(request, 'messenger/sent_messages.html', context)
