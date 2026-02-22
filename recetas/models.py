from django.db import models
from django.contrib.auth.models import User # Importamos el modelo de usuario para relacionar las recetas con los usuarios que las crean.

# Los modelos en Django se definen como clases que heredan de models.Model. Cada clase representa una tabla en la base de datos, y cada atributo de la clase representa un campo en esa tabla.
# Por lo tanto definimos un modelo llamado Receta que tiene varios campos: título, ingredientes, instrucciones, fecha de creación y autor. El campo autor es una clave foránea que se relaciona con el modelo User, lo que permite asociar cada receta con un usuario específico.

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Receta(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    instrucciones = models.TextField()
    tiempo_preparacion = models.IntegerField(default=0)
    
    # "Choices" es una forma de limitar las opciones que un campo puede tener. En este caso, el campo dificultad solo puede tomar los valores 'facil', 'media' o 'dificil'. Esto es útil para mantener la integridad de los datos y facilitar la validación. 
    DIFICULTAD_CHOICES = [
        ('facil', 'Fácil'),
        ('media', 'Media'),
        ('dificil', 'Difícil'),
    ]
    dificultad = models.CharField(max_length=20, choices=DIFICULTAD_CHOICES, default='facil')
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    # Relaciones (Puntos clave del examen)
    # Una categoría tiene muchas recetas (ForeignKey)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    # Un usuario (autor) tiene muchas recetas
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo

class Ingrediente(models.Model):
    nombre = models.CharField(max_length=100)
    cantidad = models.CharField(max_length=50)
    # Relación: Cada ingrediente pertenece a una receta
    receta = models.ForeignKey(Receta, on_delete=models.CASCADE, related_name='ingredientes')

    def __str__(self):
        return self.nombre
