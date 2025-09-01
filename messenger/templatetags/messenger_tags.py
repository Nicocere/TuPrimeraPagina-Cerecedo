from django import template
from messenger.models import Mensaje

register = template.Library()

@register.simple_tag
def unread_messages_count(user):
    """Devuelve el número de mensajes no leídos para un usuario"""
    if user.is_authenticated:
        return Mensaje.objects.filter(destinatario=user, leido=False).count()
    return 0

@register.inclusion_tag('messenger/unread_badge.html')
def unread_messages_badge(user):
    """Muestra una insignia con el número de mensajes no leídos"""
    count = unread_messages_count(user)
    return {'count': count}
