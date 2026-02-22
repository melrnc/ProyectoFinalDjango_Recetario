from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(label='Tu nombre', max_length=50)
    email = forms.EmailField(label='Correo electrónico')
    mensaje = forms.CharField(label='Mensaje', widget=forms.Textarea)
