from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Autor, Categoria, Post
from accounts.models import Perfil

class Command(BaseCommand):
    help = 'Poblar la base de datos con datos de prueba'

    def handle(self, *args, **options):
        self.stdout.write("Iniciando población de la base de datos...")

        # Crear categorías
        categorias_data = [
            ("Tecnología", "Artículos sobre tecnología y programación"),
            ("Ciencia", "Descubrimientos y noticias científicas"),
            ("Educación", "Recursos y metodologías educativas"),
            ("Salud", "Consejos y noticias sobre salud"),
            ("Deportes", "Noticias y análisis deportivos")
        ]

        self.stdout.write("Creando categorías...")
        for nombre, descripcion in categorias_data:
            categoria, created = Categoria.objects.get_or_create(
                nombre=nombre,
                defaults={'descripcion': descripcion}
            )
            if created:
                self.stdout.write(f"✅ Categoría creada: {nombre}")
            else:
                self.stdout.write(f"📝 Categoría ya existe: {nombre}")

        # Crear usuario de prueba
        self.stdout.write("Creando usuario de prueba...")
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
            self.stdout.write("✅ Usuario de prueba creado")
        else:
            self.stdout.write("📝 Usuario de prueba ya existe")

        # Crear autor
        self.stdout.write("Creando autor...")
        autor, created = Autor.objects.get_or_create(
            user=user,
            defaults={
                'nombre': 'Usuario de Prueba',
                'email': 'test@example.com'
            }
        )
        if created:
            self.stdout.write("✅ Autor creado")
        else:
            self.stdout.write("📝 Autor ya existe")

        # Crear posts de prueba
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
                    <li><strong>Seguridad:</strong> Protección contra ataques comunes</li>
                </ul>
                <p>¡Comienza tu viaje en el desarrollo web con Django hoy mismo!</p>''',
                'categoria': 'Tecnología'
            },
            {
                'titulo': 'El futuro de la Inteligencia Artificial',
                'subtitulo': 'Explorando las tendencias y avances más prometedores en IA',
                'contenido': '''<h2>Tendencias emergentes en IA</h2>
                <p>La inteligencia artificial está transformando industrias completas. Desde el procesamiento de lenguaje natural hasta la visión por computadora.</p>
                <h3>Áreas de mayor impacto:</h3>
                <ol>
                    <li>Medicina personalizada</li>
                    <li>Vehículos autónomos</li>
                    <li>Asistentes virtuales</li>
                    <li>Análisis predictivo</li>
                </ol>
                <p>El futuro es prometedor y lleno de posibilidades.</p>''',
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
                    <li>Presentaciones estudiantiles</li>
                </ul>''',
                'categoria': 'Educación'
            }
        ]

        self.stdout.write("Creando posts de prueba...")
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
            if created:
                self.stdout.write(f"✅ Post creado: {post_data['titulo']}")
            else:
                self.stdout.write(f"📝 Post ya existe: {post_data['titulo']}")

        self.stdout.write("🎉 ¡Base de datos poblada exitosamente!")
        self.stdout.write(f"📊 Estadísticas:")
        self.stdout.write(f"   - Categorías: {Categoria.objects.count()}")
        self.stdout.write(f"   - Usuarios: {User.objects.count()}")
        self.stdout.write(f"   - Autores: {Autor.objects.count()}")
        self.stdout.write(f"   - Posts: {Post.objects.count()}")
        
        self.stdout.write(self.style.SUCCESS('Comando ejecutado exitosamente!'))
