from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Proyecto
from .forms import ProyectoForm, RegistroForm # <-- Importamos el nuevo

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST) # <-- Usamos el personalizado
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('inicio')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})

# Vista de Inicio
def home(request):
    return render(request, 'proyectos/home.html')

# Vista para crear un nuevo proyecto
@login_required
def registrar_proyecto(request):
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save(commit=False)
            proyecto.estudiante = request.user
            proyecto.save()
            return redirect('mis_proyectos')
    else:
        form = ProyectoForm()
    return render(request, 'proyectos/registrar.html', {'form': form})

# Vista para ver los proyectos del estudiante (ESTA ES LA QUE TE FALLABA)
@login_required
def mis_proyectos(request):
    proyectos = Proyecto.objects.filter(estudiante=request.user)
    return render(request, 'proyectos/mis_proyectos.html', {'proyectos': proyectos})