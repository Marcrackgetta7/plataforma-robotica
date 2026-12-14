# ruta: usuarios/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ('email', 'first_name', 'last_name', 'rol', 'is_staff', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    list_filter = ('rol', 'is_staff', 'is_superuser', 'is_active')
    ordering = ('email',)


    fieldsets = (
        ('Credenciales', {'fields': ('email', 'password')}), 
        ('Información Personal', {'fields': ('first_name', 'last_name')}),
        ('Permisos de Sistema', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Auditoría y Seguridad del Club', {
            'fields': ('rol', 'debe_cambiar_password', 'fecha_aceptacion_terminos')
        }),
    )

    readonly_fields = ('fecha_aceptacion_terminos',)