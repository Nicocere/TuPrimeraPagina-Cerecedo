# TuPrimeraPaginaCerecedo

Proyecto desarrollado con Django como entrega académica para el curso "Tu Primera Página Web con Django".

---

## 📚 Descripción General

Este sitio web es un blog sencillo que permite gestionar autores, categorías y publicaciones. Además, incluye un buscador de posts por título. El objetivo es servir como introducción práctica al desarrollo web con Django, aplicando el patrón MVT (Modelo - Vista - Template).

---

## 🚀 Funcionalidades Principales

- Creación y gestión de autores
- Creación y gestión de categorías
- Publicación de posts
- Búsqueda de posts por título
- Navegación intuitiva entre secciones

---

## 🏗️ Estructura del Proyecto

El proyecto implementa:

- Herencia de plantillas HTML
- Tres modelos principales: `Autor`, `Categoria` y `Post`
- Formularios para la inserción de datos en cada modelo
- Formulario de búsqueda de posts
- Base de datos SQLite3 incluida
- URLs organizadas para cada funcionalidad

---

## 🗂️ Modelos

```python
class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha_creacion = models.DateField(auto_now_add=True)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)
```

---

## ⚙️ Instalación y Puesta en Marcha

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/TuPrimeraPaginaCerecedo.git
   cd TuPrimeraPaginaCerecedo
   ```

2. **Crear y activar un entorno virtual (recomendado):**
   ```bash
   python -m venv env
   source env/Scripts/activate      # (Windows - Git Bash)
   # o
   env\Scripts\activate.bat         # (Windows - CMD)
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplicar migraciones:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Iniciar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

6. **Acceder a la aplicación:**
   Abre tu navegador y visita: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🌐 Navegación y URLs

| Funcionalidad    | URL           |
| ---------------- | ------------- |
| Página principal | `/`           |
| Crear Autor      | `/autor/`     |
| Crear Categoría  | `/categoria/` |
| Crear Post       | `/post/`      |
| Buscar Post      | `/buscar/`    |

---

## 📝 Estructura de Templates

El sistema utiliza herencia de plantillas para mantener un diseño coherente y facilitar la extensión de funcionalidades:

- `base.html` → Plantilla base común
- `index.html` → Página principal
- `formulario.html` → Formularios de creación
- `buscar.html` → Buscador de posts

---

## 📌 Detalles Técnicos

- Los modelos están relacionados mediante claves foráneas.
- El buscador permite filtrar posts por coincidencias parciales en el título.
- Se utiliza SQLite3 como base de datos por defecto.
- El diseño es simple y funcional, sin CSS externo para facilitar la comprensión del código.

---

## 👤 Autor

Nicolás Cerecedo  
GitHub: [Nicocere](https://github.com/Nicocere)

Este proyecto forma parte de la entrega académica del curso de Python con Django.
