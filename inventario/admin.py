# ruta: inventario/admin.py
from django.contrib import admin
from .models import Componente, Movimiento, DetalleMovimiento

@admin.register(Componente)
class ComponenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cantidad', 'ubicacion')
    search_fields = ('nombre', 'ubicacion')

class DetalleMovimientoInline(admin.TabularInline):
    model = DetalleMovimiento
    extra = 1

@admin.register(Movimiento)
class MovimientoAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'tipo', 'motivo', 'responsable')
    list_filter = ('tipo', 'fecha')
    search_fields = ('responsable__email', 'responsable__first_name', 'responsable__last_name', 'motivo')
    inlines = [DetalleMovimientoInline]  # Esto incrusta los componentes dentro del movimiento