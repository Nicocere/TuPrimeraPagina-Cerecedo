from django.db import models
from ckeditor.fields import RichTextField
from django.urls import reverse

# Create your models here.

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name_plural = "Categorías"

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=300, default="", blank=True, help_text="Descripción corta del post")
    contenido = RichTextField()
    imagen = models.ImageField(upload_to='posts/', blank=True, null=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo
    
    def get_absolute_url(self):
        return reverse('pages:detail', kwargs={'pk': self.pk})
    
    class Meta:
        ordering = ['-fecha_creacion']
        verbose_name = "Publicación"
        verbose_name_plural = "Publicaciones"