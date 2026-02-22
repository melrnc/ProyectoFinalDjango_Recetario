from django.contrib import admin
from django.urls import path, include # Importo include para conectar mis aplicaciones
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Ruta del panel de administración (Punto 2.1 del PDF)
    path('admin/', admin.site.urls),

    # Conecto las URLs de mi aplicación 'gestion' para la página de inicio
    path('', include('gestion.urls')),

    # Conecto las URLs de mi aplicación 'recetas' para toda la lógica de los platos
    path('recetas/', include('recetas.urls')),

    # Esta línea es fundamental: habilita el sistema de login/logout de Django
    # automáticamente busca en la carpeta 'registration/' que creamos antes.
    path('accounts/', include('django.contrib.auth.urls')),
]

# Servir archivos media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)