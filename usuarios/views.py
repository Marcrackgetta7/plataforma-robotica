import os

from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import AdminCrearUsuarioForm, PrimerInicioForm


def terminos_view(request):
    return render(request, 'legal/terminos.html')


def privacidad_view(request):
    return render(request, 'legal/privacidad.html')


def registro_view(request):
    messages.warning(request, 'El registro publico esta desactivado. Contacte al administrador.')
    return redirect('login')


@login_required
def crear_usuario_admin_view(request):
    if request.user.rol != 'Admin':
        return redirect('dashboard')

    if request.method == 'POST':
        form = AdminCrearUsuarioForm(request.POST)
        if form.is_valid():
            password_inicial = os.getenv('DEFAULT_USER_PASSWORD')
            if not password_inicial:
                messages.error(request, 'No se ha configurado DEFAULT_USER_PASSWORD en las variables de entorno.')
                return redirect('crear_usuario_admin')
            usuario = form.save(commit=False)
            usuario.set_password(password_inicial)
            usuario.debe_cambiar_password = True
            usuario.save()
            messages.success(request, f'Usuario {usuario.email} creado con exito.')
            return redirect('crear_usuario_admin')
    else:
        form = AdminCrearUsuarioForm()

    return render(request, 'usuarios/crear_usuario.html', {'form': form})


@login_required
def primer_inicio_view(request):
    """Completa el primer acceso y mantiene la sesion activa."""
    if not request.user.debe_cambiar_password:
        return redirect('dashboard')

    if request.method == 'POST':
        form = PrimerInicioForm(request.POST)
        if form.is_valid():
            request.user.set_password(form.cleaned_data['nueva_password'])
            request.user.debe_cambiar_password = False
            request.user.fecha_aceptacion_terminos = timezone.now()
            request.user.save()
            update_session_auth_hash(request, request.user)

            messages.success(request, 'Cuenta configurada. Bienvenido al Club de Robotica.')
            return redirect('dashboard')
    else:
        form = PrimerInicioForm()

    return render(request, 'usuarios/primer_inicio.html', {'form': form})
