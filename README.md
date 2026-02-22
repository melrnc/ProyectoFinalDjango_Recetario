# 🍽️ Recetario Django

Práctica final de Django — Programación de Aplicaciones Utilizando Frameworks
2º DAW · I.E.S. Juan Bosco · Profesor: Alberto Abellán · Autora: Melody Rincón Abengózar

---

## 📄 Descripción del proyecto

Este proyecto es una aplicación web de recetario personal desarrollada en Django. Permite a los usuarios visualizar una colección de recetas organizadas por categorías y niveles de dificultad. Se ha implementado un sistema de autenticación completo y un entorno administrativo para la gestión de contenidos.

### Funcionalidades principales:
* **Listado Dinámico**: Visualización de todas las recetas almacenadas en SQLite, con tarjetas pastel modernas.
* **Detalle de Recetas**: Vista individual para cada plato con sus ingredientes, pasos e imagen.
* **Autenticación**: Sistema de Login y Logout para proteger la creación de contenido.
* **Gestión de Recetas**: Formulario de creación disponible solo para usuarios autenticados, con campos personalizados y selección de categoría.
* **Panel Administrativo**: Gestión total de Categorías, Recetas e Ingredientes.
* **Diseño Pastel Moderno**: Navbar y tarjetas con colores pastel (rosa, azul, verde, celeste), bordes redondeados y separación visual.
* **Bootstrap Minty**: Tema Minty aplicado para un look moderno y agradable.
* **Personalización CSS**: Archivo estilos.css para adaptar la paleta y detalles visuales.

**Tecnologías usadas:** Python, Django 6.x, SQLite, Bootstrap 5 (Minty), CSS personalizado.

---

## ▶️ Cómo ejecutar el proyecto

### 1. Clonar o descomprimir
Descomprime el archivo y entra en la carpeta raíz (donde se encuentra manage.py).

### 2. Crear y activar el entorno virtual
```bash
# Windows
python -m venv entorno_django
.\entorno_django\Scripts\activate

# Mac / Linux
python -m venv entorno_django
source entorno_django/bin/activate
```

### 3. Instalar dependencias y preparar DB
```bash
pip install django
python manage.py makemigrations
python manage.py migrate
```

### 4. Arrancar el servidor
```bash
python manage.py runserver
```

---

## 👤 Usuarios de prueba

Para facilitar la corrección, he creado un superusuario con acceso total:

| Usuario | Contraseña | Rol |
| --- | --- | --- |
| admin | admin123 | Superusuario (Acceso a /admin/) |

> **Panel de administración:** http://127.0.0.1:8000/admin/

---

## 🧪 Guía de pruebas (Paso a paso)

### Paso 1 — Navegación Pública

* Entra en http://127.0.0.1:8000/ para ver el **Inicio**.
* Ve a http://127.0.0.1:8000/recetas/ para ver el **Listado**.
* Las recetas se muestran en tarjetas pastel, con categoría, dificultad, imagen y botón de acceso.
* Haz clic en una receta para ver sus **Detalles**.

### Paso 2 — Autenticación y Seguridad

* Haz clic en **"Iniciar Sesión"** o ve a http://127.0.0.1:8000/accounts/login/.
* Introduce las credenciales de prueba (**admin** / **admin123**).
* Una vez logueado, aparecerá el botón **"+ Nueva Receta"** destacado en el navbar.
* También verás el botón **"Salir (usuario)"** en azul pastel.

### Paso 3 — Creación de contenido

* Ve a http://127.0.0.1:8000/recetas/nueva/.
* Rellena el formulario y guarda.
* ✅ El sistema asignará automáticamente al usuario actual como **autor**.
* Los ingredientes se gestionan desde el panel de administración.

---

## 🗂️ Estructura del proyecto

```text
recetario/
├── recetario/           # Configuración (settings.py, urls.py principal)
├── gestion/             # App de páginas generales y plantillas base
│   ├── urls.py          # Namespace 'gestion'
│   └── templates/
│       ├── gestion/     # base.html, inicio.html
│       └── registration/# login.html (Plantilla para auth de Django)
├── recetas/             # App de lógica de negocio
│   ├── models.py        # Receta, Categoria, Ingrediente
│   ├── views.py         # lista_recetas, detalles_recetas, nueva_receta
│   ├── forms.py         # Formulario basado en el modelo Receta
│   └── urls.py          # Namespace 'recetas'
└── manage.py
```

---

## 📝 Notas técnicas para la corrección

* **Namespaces**: Se han utilizado app_name en todas las apps para evitar conflictos.
* **Protección de Vistas**: Uso del decorador @login_required en la creación de recetas.
* **Asignación de Autor**: El campo autor se asigna mediante commit=False en la vista.
* **Mensajes**: Uso de django.contrib.messages para notificaciones.
* **Herencia**: Uso de base.html centralizado para un diseño consistente.
* **Colores Pastel**: Navbar y tarjetas con colores pastel, bordes redondeados y separación visual.
* **Bootstrap Minty**: Tema Minty aplicado y estilos personalizados en estilos.css.
* **Gestión de Ingredientes**: Los ingredientes se gestionan desde el admin para cumplir requisitos de práctica.
