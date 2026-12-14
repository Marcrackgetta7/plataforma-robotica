# ruta: usuarios/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager

class Usuario(AbstractUser):
    """Usuario del sistema autenticado por email."""

    ROLES = (
        ('Admin', 'Administrador'),
        ('Estudiante', 'Estudiante'),
    )

    username = None
    email = models.EmailField('correo electrónico', unique=True)
    rol = models.CharField(max_length=20, choices=ROLES, default='Estudiante')

    debe_cambiar_password = models.BooleanField(default=True)

    fecha_aceptacion_terminos = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True,
        verbose_name='Fecha de aceptación de términos',
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        # Intentamos armar el nombre y apellido real
        nombre_completo = f"{self.first_name} {self.last_name}".strip()
        if nombre_completo:
            return f"{nombre_completo} ({self.rol})"
        # Si no tiene registrado un nombre, mostramos su correo
        return f"{self.email} ({self.rol})"


class ConfiguracionPortal(models.Model):
    """Contenido editable que se muestra en el portal publico."""

    bienvenida = models.TextField(default='¡Hola! Bienvenido al sistema del club. Desde aquí podrás consultar el catálogo y el cronograma.')
    historia = models.TextField(default='[Espacio reservado para redactar la historia del club...]')
    logros = models.TextField(default='Próximamente publicaremos nuestros logros.')

    class Meta:
        verbose_name_plural = 'Configuraciones del Portal'

    def __str__(self):
        return 'Contenido de la Pantalla de Estudiantes'


class Logro(models.Model):
    """Publicacion visual para destacar hitos del club en el portal."""

    titulo = models.CharField(max_length=200, verbose_name='Título del Logro')
    contenido = models.TextField(verbose_name='Historia y Detalles')
    imagen_portada = models.ImageField(upload_to='logros/', null=True, blank=True, verbose_name='Foto de Portada')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Logro'
        verbose_name_plural = 'Logros'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.titulo