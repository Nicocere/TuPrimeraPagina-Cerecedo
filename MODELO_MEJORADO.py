# Instalar django-ckeditor
# pip install django-ckeditor

# En models.py agregar:
from ckeditor.fields import RichTextField

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=300)  # Segundo CharField
    contenido = RichTextField()  # CKEditor
    imagen = models.ImageField(upload_to='posts/', blank=True, null=True)
    fecha_creacion = models.DateField(auto_now_add=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)

# En settings.py INSTALLED_APPS agregar:
'ckeditor',
