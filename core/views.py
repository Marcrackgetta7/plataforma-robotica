# ruta: core/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.http import HttpResponse  # <-- Añadido para el ping
from cronograma.models import Actividad
from inventario.models import Componente, Movimiento
from usuarios.forms import ConfiguracionPortalForm, LogroForm
from usuarios.models import ConfiguracionPortal, Logro
from django.views.generic.detail import DetailView

def ping_robot(request):
    """Vista señuelo para UptimeRobot. Mantiene despierto el servidor sin tocar la BD."""
    return HttpResponse("Pong! Servidor despierto y BD durmiendo.")


def portal_view(request):
    """Renderiza el portal publico y los logros visibles para estudiantes."""
    configuracion, _ = ConfiguracionPortal.objects.get_or_create(id=1)
    logros = Logro.objects.all()
    return render(request, 'portal.html', {
        'configuracion': configuracion,
        'logros': logros,
    })


@login_required
def dashboard_view(request):
    if request.user.rol != 'Admin':
        return redirect('portal')

    configuracion, _ = ConfiguracionPortal.objects.get_or_create(id=1)
    total_componentes = Componente.objects.count()
    bajo_stock = Componente.objects.filter(cantidad__lt=5).count()
    
    # CORRECCIÓN CRÍTICA: Ajustado para soportar múltiples componentes (detalles) en un solo movimiento
    ultimos_movimientos = Movimiento.objects.prefetch_related('detalles__componente').order_by('-id')[:5]
    
    hoy = timezone.now().date()
    proximas_actividades = Actividad.objects.filter(fecha__gte=hoy).order_by('fecha', 'hora')[:4]

    return render(request, 'dashboard.html', {
        'total_componentes': total_componentes,
        'bajo_stock': bajo_stock,
        'ultimos_movimientos': ultimos_movimientos,
        'proximas_actividades': proximas_actividades,
        'configuracion': configuracion,
    })


@login_required
def editar_portal_view(request):
    """Permite al administrador editar el contenido del portal publico."""
    if request.user.rol != 'Admin':
        return redirect('portal')

    configuracion, _ = ConfiguracionPortal.objects.get_or_create(id=1)

    if request.method == 'POST':
        form = ConfiguracionPortalForm(request.POST, instance=configuracion)
        if form.is_valid():
            form.save()
            return redirect('portal')
    else:
        form = ConfiguracionPortalForm(instance=configuracion)

    return render(request, 'editar_portal.html', {'form': form})


@login_required
def crear_logro_view(request):
    if request.user.rol != 'Admin':
        return redirect('portal')

    if request.method == 'POST':
        form = LogroForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('portal')
    else:
        form = LogroForm()

    return render(request, 'crear_logro.html', {'form': form})

class DetalleLogroView(DetailView):
    model = Logro
    template_name = 'detalle_logro.html' # Lo buscará directamente en tu carpeta templates
    context_object_name = 'logro'