# ruta: core/urls.py
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

# Agregamos ping_robot a tu importación original
from core.views import (
    crear_logro_view, dashboard_view, editar_portal_view, 
    portal_view, DetalleLogroView, ping_robot
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('panel/', dashboard_view, name='dashboard'),
    path('', portal_view, name='portal'),
    path('editar-portal/', editar_portal_view, name='editar_portal'),
    path('panel/logros/nuevo/', crear_logro_view, name='crear_logro'),
    path('logro/<int:pk>/', DetalleLogroView.as_view(), name='detalle_logro'),
    path('auth/', include('usuarios.urls')),
    path('inventario/', include('inventario.urls')),
    path('cronograma/', include('cronograma.urls')),
    path('manifest.json', TemplateView.as_view(template_name='manifest.json', content_type='application/json'), name='manifest'),
    path('sw.js', TemplateView.as_view(template_name='sw.js', content_type='application/javascript'), name='sw'),
    
    # <-- LA RUTA SEÑUELO PARA UPTIMEROBOT -->
    path('ping/', ping_robot, name='ping'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)