# Proyecto Final Django - Blog Personal

Este sitio web fue desarrollado como parte del proyecto final del curso. Es una aplicación de blog donde los usuarios pueden registrarse, ver publicaciones, enviar mensajes y gestionar su perfil.

## Funcionalidades principales

- Registro, login y logout de usuarios
- Página "Acerca de mí"
- Listado de publicaciones con buscador
- Crear, editar y eliminar publicaciones
- Perfil con imagen, biografía y cambio de contraseña
- Sistema de mensajería entre usuarios

## Cómo correrlo localmente

1. Clonar el repo:
```bash
git clone https://github.com/MiUsuario/TuBlogFinal-Cerecedo.git
```

2. Crear entorno virtual e instalar dependencias:
```bash
python -m venv env
source env/bin/activate  # o .\env\Scripts\activate en Windows
pip install -r requirements.txt
```

3. Migraciones y levantar el servidor:
```bash
python manage.py migrate
python manage.py runserver
```

⚠️ **Nota:** No se incluye la base de datos (db.sqlite3) ni las imágenes (/media/), estos se generan al correr localmente.

## Estructura del proyecto

- **accounts/**: autenticación y perfiles
- **blog/**: modelo principal (posts o páginas)
- **messenger/**: mensajes entre usuarios
- **templates/**: herencia de templates + navbar
- **static/**: assets como CSS e imágenes del diseño

## Requisitos cumplidos

✅ CBVs con mixins  
✅ Decoradores en funciones  
✅ Herencia de templates  
✅ CRUD completo  
✅ Mensajería  
✅ Perfil editable con imagen  
✅ Gitignore correcto  
✅ Requisitos funcionales y estéticos según consigna
