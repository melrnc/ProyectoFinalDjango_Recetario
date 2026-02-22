from django import forms
from .models import Receta

class RecetaForm(forms.ModelForm):
    # Configuro mi formulario basándome en el modelo de Receta que definí antes.
    class Meta:
        model = Receta
        # Elijo los campos que quiero que aparezcan en la web. 
        # No incluyo 'autor' ni 'fecha' porque esos los gestiono yo automáticamente en la vista.
        fields = [
            'titulo', 'descripcion', 'instrucciones', 'tiempo_preparacion', 'dificultad', 'categoria'
        ]
        
        # Añado widgets para que los cuadros de texto sean más cómodos de escribir.
        widgets = {
            'instrucciones': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Escribe aquí los pasos de tu receta...'}),
            'descripcion': forms.Textarea(attrs={'rows': 2}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
        }