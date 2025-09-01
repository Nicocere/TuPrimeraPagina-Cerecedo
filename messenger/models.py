from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Mensaje(models.Model):
    remitente = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='mensajes_enviados'
    )
    destinatario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='mensajes_recibidos'
    )
    asunto = models.CharField(max_length=200)
    contenido = models.TextField()
    leido = models.BooleanField(default=False)
    fecha_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_envio']
        verbose_name = 'Mensaje'
        verbose_name_plural = 'Mensajes'

    def __str__(self):
        return f"{self.remitente.username} → {self.destinatario.username}: {self.asunto}"

    def marcar_como_leido(self):
        """Marca el mensaje como leído"""
        self.leido = True
        self.save()

    def get_absolute_url(self):
        return reverse('messenger:message_detail', kwargs={'pk': self.pk})
