from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView

from .models import Actividad


@login_required
def lista_actividades_view(request):
    """Muestra un unico listado y deja las acciones admin al template."""
    actividades = Actividad.objects.all().order_by('fecha', 'hora')
    return render(request, 'cronograma/lista_actividades.html', {'actividades': actividades})


@login_required
def detalle_actividad_view(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    return render(request, 'cronograma/detalle_actividad.html', {'actividad': actividad})


class CrearActividadView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Actividad
    fields = ['titulo', 'fecha', 'hora', 'lugar', 'descripcion', 'imagen']
    template_name = 'cronograma/crear_actividad.html'
    success_url = reverse_lazy('lista_actividades')

    def test_func(self):
        return self.request.user.rol == 'Admin'
