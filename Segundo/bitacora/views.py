from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from .forms import RegistroEstudianteForm, LoginForm, BitacoraForm
from .models import Bitacora


def registro_estudiante(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistroEstudianteForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # ASIGNACIÓN AUTOMÁTICA AL GRUPO
            grupo, _ = Group.objects.get_or_create(name='Estudiante')
            user.groups.add(grupo)

            # Iniciar sesión automáticamente
            login(request, user)

            return redirect('exito')
    else:
        form = RegistroEstudianteForm()
    return render(request, 'bitacora/registro.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'bitacora/login.html', {'form': form})


@require_http_methods(["POST"])
def logout_view(request):
    logout(request)
    return redirect('login')


def exito(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'bitacora/exito.html')


@login_required(login_url='login')
def dashboard(request):
    registros = Bitacora.objects.filter(estudiante=request.user).order_by('-fecha')
    if request.method == 'POST':
        form = BitacoraForm(request.POST)
        if form.is_valid():
            bitacora = form.save(commit=False)
            bitacora.estudiante = request.user
            bitacora.save()
            return redirect('dashboard')
    else:
        form = BitacoraForm()
    return render(request, 'bitacora/dashboard.html', {'registros': registros, 'form': form})