from django.shortcuts import render
from .forms import ContactoForm
from django.contrib import messages

# Create your views here.
def inicio(request): 
    return render(request, 'gestion/inicio.html')

def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            messages.success(request, '¡Mensaje enviado correctamente!')
            form = ContactoForm()  # Limpiar el formulario
    else:
        form = ContactoForm()
    return render(request, 'gestion/contacto.html', {'form': form})