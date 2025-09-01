#!/usr/bin/env python
import os
import sys
import django

# Configurar Django
sys.path.append('c:\\Users\\cen13617\\Documents\\PythonCoder\\pythonDjango')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pythonDjango.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Autor, Categoria, Post

def main():
    print("Creando datos de prueba...")
    
    # Crear categorías
    categorias = [
        ("Tecnología", "Artículos sobre tecnología y programación"),
        ("Ciencia", "Descubrimientos y noticias científicas"),
        ("Educación", "Recursos y metodologías educativas"),
    ]
    
    for nombre, descripcion in categorias:
        categoria, created = Categoria.objects.get_or_create(
            nombre=nombre,
            defaults={'descripcion': descripcion}
        )
        print(f"Categoría {nombre}: {'creada' if created else 'ya existe'}")
    
    # Crear usuario de prueba
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'Usuario',
            'last_name': 'de Prueba'
        }
    )
    if created:
        user.set_password('testpass123')
        user.save()
    print(f"Usuario testuser: {'creado' if created else 'ya existe'}")
    
    # Crear autor
    autor, created = Autor.objects.get_or_create(
        user=user,
        defaults={
            'nombre': 'Usuario de Prueba',
            'email': 'test@example.com'
        }
    )
    print(f"Autor: {'creado' if created else 'ya existe'}")
    
    # Crear posts
    posts_data = [
        {
            'titulo': 'Introducción a Django',
            'subtitulo': 'Aprende los fundamentos del framework web más popular de Python',
            'contenido': '''<h2>¿Qué es Django?</h2>
            <p>Django es un framework web de alto nivel escrito en Python que fomenta el desarrollo rápido y el diseño limpio y pragmático.</p>
            <h3>Características principales:</h3>
            <ul>
                <li><strong>ORM integrado:</strong> Manejo de base de datos sin SQL directo</li>
                <li><strong>Admin automático:</strong> Interfaz de administración lista para usar</li>
                <li><strong>Sistema de templates:</strong> Separación clara entre lógica y presentación</li>
            </ul>''',
            'categoria': 'Tecnología'
        },
        {
            'titulo': 'El futuro de la Inteligencia Artificial',
            'subtitulo': 'Explorando las tendencias y avances más prometedores en IA',
            'contenido': '''<h2>Tendencias emergentes en IA</h2>
            <p>La inteligencia artificial está transformando industrias completas.</p>
            <h3>Áreas de mayor impacto:</h3>
            <ol>
                <li>Medicina personalizada</li>
                <li>Vehículos autónomos</li>
                <li>Asistentes virtuales</li>
            </ol>''',
            'categoria': 'Tecnología'
        },
        {
            'titulo': 'Metodologías de aprendizaje activo',
            'subtitulo': 'Técnicas para mejorar la participación estudiantil',
            'contenido': '''<h2>¿Qué es el aprendizaje activo?</h2>
            <p>El aprendizaje activo es una metodología que involucra a los estudiantes en el proceso de aprendizaje.</p>
            <h3>Técnicas efectivas:</h3>
            <ul>
                <li>Debates y discusiones</li>
                <li>Trabajo en grupos pequeños</li>
                <li>Resolución de problemas</li>
            </ul>''',
            'categoria': 'Educación'
        }
    ]
    
    for post_data in posts_data:
        categoria = Categoria.objects.get(nombre=post_data['categoria'])
        post, created = Post.objects.get_or_create(
            titulo=post_data['titulo'],
            defaults={
                'subtitulo': post_data['subtitulo'],
                'contenido': post_data['contenido'],
                'autor': autor,
                'categoria': categoria,
                'activo': True
            }
        )
        print(f"Post '{post_data['titulo']}': {'creado' if created else 'ya existe'}")
    
    print("\n✅ ¡Datos de prueba creados exitosamente!")
    print(f"📊 Estadísticas:")
    print(f"   - Categorías: {Categoria.objects.count()}")
    print(f"   - Usuarios: {User.objects.count()}")
    print(f"   - Autores: {Autor.objects.count()}")
    print(f"   - Posts: {Post.objects.count()}")

if __name__ == '__main__':
    main()
