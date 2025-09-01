from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    biografia = models.TextField(max_length=500, blank=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    website = models.URLField(blank=True)
    ubicacion = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"Perfil de {self.user.username}"
    
    def get_absolute_url(self):
        return reverse('accounts:perfil', kwargs={'pk': self.pk})

# Señal para crear perfil automáticamente
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def crear_perfil(sender, instance, created, **kwargs):
    if created:
        Perfil.objects.create(user=instance)

@receiver(post_save, sender=User)
def guardar_perfil(sender, instance, **kwargs):
    instance.perfil.save()