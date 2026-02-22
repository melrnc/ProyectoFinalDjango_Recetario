from django.urls import path
from . import views

# Defino el nombre de la app para poder usarlo en las plantillas como 'recetas:nueva_receta'
app_name = 'recetas' 

urlpatterns = [ 
    # Ruta para ver el listado completo de mis platos
    path('', views.lista_recetas, name='lista_recetas'),
    
    # Ruta para ver una receta concreta usando su ID (ej: /recetas/5/)
    path('<int:id>/', views.detalles_recetas, name='detalles_recetas'),
    
    # Ruta para el formulario de creación. He usado 'nueva/' porque es más intuitivo
    # y conecta directamente con mi función views.nueva_receta
    path('nueva/', views.nueva_receta, name='nueva_receta'),
    path('editar/<int:pk>/', views.editar_receta, name='editar_receta'),
    path('eliminar/<int:pk>/', views.eliminar_receta, name='eliminar_receta'),
]