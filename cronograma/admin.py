# ruta: cronograma/admin.py
# Propósito: Mostrar el cronograma.

from django.contrib import admin
from .models import Actividad

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'hora', 'lugar')
    list_filter = ('fecha', 'lugar')
    search_fields = ('titulo', 'lugar')