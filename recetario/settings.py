import os
from pathlib import Path

# 1. DEFINICIÓN DE RUTAS
# Esta es la base de mi proyecto. Path(__file__) detecta dónde está este archivo.
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. SEGURIDAD
SECRET_KEY = 'django-insecure-@w=k*hqxgyw@er$n7ax^)p6o=cws5%uy#3=v1()!yz)m_qij4w'
DEBUG = True
ALLOWED_HOSTS = []

# 3. MIS APLICACIONES
# Aquí registro mis apps y las librerías externas como Crispy Forms.
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Mis aplicaciones
    'gestion',
    'recetas',
    
    # Librerías para formularios (Punto 3.2 del PDF)
    'crispy_forms',
    'crispy_bootstrap5',
]

# Configuro Crispy para que use Bootstrap 5
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'recetario.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [], # Si creas una carpeta templates global, se pondría aquí
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'recetario.wsgi.application'

# 4. BASE DE DATOS
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 5. VALIDACIÓN DE CONTRASEÑAS
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# 6. IDIOMA Y HORA
# Cambio el idioma a español para que mi web se vea profesional.
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'Europe/Madrid'
USE_I18N = True
USE_TZ = True

# 7. ARCHIVOS ESTÁTICOS (Punto 3.4 del PDF)
# Configuro la carpeta static para que mis estilos CSS carguen correctamente.
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'gestion' / 'static',
]

# 9. ARCHIVOS MULTIMEDIA (Imágenes de recetas)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 8. AUTENTICACIÓN (Punto 2.4 del PDF)
# Configuro las redirecciones para el login y el logout.
LOGIN_REDIRECT_URL = 'recetas:lista_recetas'
LOGOUT_REDIRECT_URL = 'gestion:inicio'

# Tipo de ID por defecto
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'