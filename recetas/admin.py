from django.contrib import admin
from .models import Categoria, Receta, Ingrediente
# Los modelos sirven para definir la estructura de la base de datos. En este caso, tenemos tres modelos: Categoria, Receta e Ingrediente. Cada modelo representa una tabla en la base de datos y cada atributo del modelo representa un campo en esa tabla.

# 1. Registramos el modelo Categoria en el admin de Django para crear, editar y eliminar categorías desde la interfaz de administración.
admin.site.register(Categoria) 

# 2. Registramos el modelo Receta en el admin de Django para gestionar las recetas desde la interfaz de administración.
admin.site.register(Receta)

# 3. Registramos el modelo Ingrediente en el admin de Django para gestionar los ingredientes desde la interfaz de administración.
admin.site.register(Ingrediente)
