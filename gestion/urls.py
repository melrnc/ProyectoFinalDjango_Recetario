from django.urls import path
from . import views

app_name = 'gestion' # Importante: añadir esto para evitar conflictos de nombres en las URLs. Al definir un app_name, podemos usarlo para referenciar las URLs de esta aplicación de forma única en todo el proyecto.

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('contacto/', views.contacto, name='contacto'),
]