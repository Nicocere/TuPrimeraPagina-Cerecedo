from django.contrib import admin
from .models import Mensaje


@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ['remitente', 'destinatario', 'asunto', 'leido', 'fecha_envio']
    list_filter = ['leido', 'fecha_envio']
    search_fields = ['remitente__username', 'destinatario__username', 'asunto', 'contenido']
    readonly_fields = ['fecha_envio']
    list_per_page = 20
    
    fieldsets = (
        ('Información del Mensaje', {
            'fields': ('remitente', 'destinatario', 'asunto', 'contenido')
        }),
        ('Estado', {
            'fields': ('leido', 'fecha_envio')
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('remitente', 'destinatario')
