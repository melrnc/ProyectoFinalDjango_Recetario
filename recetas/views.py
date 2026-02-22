from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 
from .models import Receta
from .forms import RecetaForm 

# 1. Vista para listar todas mis recetas
# Aquí recupero todas las recetas que hay en la base de datos para mostrarlas en el índice.
def lista_recetas(request):
    recetas = Receta.objects.all()
    # Le paso el diccionario con las recetas a mi plantilla 'lista_recetas.html'
    return render(request, 'recetas/lista_recetas.html', {'recetas': recetas})

# 2. Vista para ver los detalles de cada plato
# Uso get_object_or_404 para que, si busco una receta que no existe, me lance el error automáticamente.
def detalles_recetas(request, id):
    receta = get_object_or_404(Receta, id=id)
    return render(request, 'recetas/detalles_recetas.html', {'receta': receta})

# 3. Vista para crear una nueva receta
# He añadido el decorador login_required porque solo quiero que los usuarios registrados puedan subir recetas.
@login_required 
def nueva_receta(request):
    # Si el usuario envía el formulario (POST), proceso los datos.
    if request.method == 'POST':
        # Paso los datos y los archivos (por si subo fotos de los platos) al formulario.
        form = RecetaForm(request.POST, request.FILES)
        if form.is_valid():
            # Guardo la receta pero sin hacer commit todavía para asignarme a mí mismo como autor.
            receta = form.save(commit=False)
            receta.autor = request.user 
            receta.save()
            # Si todo sale bien, mando un mensaje de éxito que se verá en la pantalla.
            messages.success(request, f'¡Genial! He publicado la receta de {receta.titulo} correctamente.')
            return redirect('recetas:lista_recetas')
        else:
            # Si hay algún error en el formulario, aviso al usuario.
            messages.error(request, 'Vaya, parece que hay algún error en los datos que he introducido.')
    else:
        # Si entro por primera vez (GET), simplemente muestro el formulario vacío.
        form = RecetaForm()
    
    return render(request, 'recetas/nueva_receta.html', {'form': form})

@login_required
def editar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    if request.method == 'POST':
        form = RecetaForm(request.POST, request.FILES, instance=receta)
        if form.is_valid():
            form.save()
            return redirect('recetas:lista_recetas')
    else:
        form = RecetaForm(instance=receta)
    return render(request, 'recetas/nueva_receta.html', {'form': form})

@login_required
def eliminar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    if request.method == 'POST':
        receta.delete()
        return redirect('recetas:lista_recetas')
    return render(request, 'recetas/confirmar_eliminar.html', {'receta': receta})