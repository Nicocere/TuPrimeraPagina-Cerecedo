# Django Blog - Proyecto Final

## Descripción General

Este proyecto es un blog completo desarrollado con Django, que permite a los usuarios:
- Registrarse, iniciar sesión y cerrar sesión
- Crear, editar, eliminar y ver publicaciones (posts/páginas)
- Buscar publicaciones por título o contenido
- Gestionar su perfil (avatar, biografía, datos personales, cambio de contraseña)
- Enviar y recibir mensajes privados entre usuarios
- Panel de administración para gestión total del sitio

## Funcionalidades Principales

- **CRUD de Posts**: Crear, leer, actualizar y eliminar publicaciones con editor enriquecido (CKEditor) e imágenes.
- **Autenticación**: Registro, login, logout y recuperación de contraseña.
- **Perfiles de Usuario**: Avatar, biografía, fecha de nacimiento, sitio web, ubicación, estadísticas personales.
- **Mensajería**: Sistema de mensajes privados entre usuarios registrados.
- **Buscador**: Búsqueda avanzada de publicaciones por título y subtítulo.
- **Panel de Administración**: Gestión total de usuarios, posts, categorías y mensajes.
- **Responsive**: Interfaz moderna y adaptable con Bootstrap 5.

## Usuario Super Admin

- **Usuario:** Nicocere
- **Contraseña:** 123Nico456
- Este usuario tiene permisos de superusuario y puede acceder a /admin para gestionar todo el sistema, incluyendo la eliminación de cualquier usuario.

## Instalación y Ejecución

1. Clona el repositorio:
   ```bash
   git clone <URL-del-repo>
   cd pythonDjango
   ```
2. Crea y activa el entorno virtual:
   ```bash
   python -m venv env
   source env/Scripts/activate  # En Windows
   # o
   source env/bin/activate      # En Linux/Mac
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Aplica migraciones y ejecuta el servidor:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
5. Accede a http://127.0.0.1:8000/

## Estructura del Proyecto

- **accounts/**: Gestión de usuarios y perfiles
- **blog/**: Publicaciones, categorías y autores
- **messenger/**: Mensajería interna
- **templates/**: Plantillas HTML
- **static/**: Archivos estáticos (CSS, imágenes)

## Requisitos Técnicos
- Python 3.13+
- Django 5.2+
- django-ckeditor
- Pillow

## Notas
- El sistema está listo para usarse localmente.
- El usuario superadmin puede crear, editar y eliminar cualquier usuario o contenido.
- Para crear más superusuarios, usa: `python manage.py createsuperuser`

---

¡Listo para usar y presentar!
