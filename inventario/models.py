# ruta: inventario/models.py
from django.db import models
from django.conf import settings
from django.utils import timezone
from cloudinary.models import CloudinaryField

class Componente(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    cantidad = models.PositiveIntegerField(default=0)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    notas = models.TextField(blank=True, null=True)

    imagen = CloudinaryField('imagen', blank=True, null=True)
    caracteristicas = models.TextField(blank=True, null=True)
    funciones = models.TextField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    precauciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

class Movimiento(models.Model):
    class Tipos(models.TextChoices):
        ENTRADA = 'Entrada', 'Entrada'
        SALIDA = 'Salida', 'Salida'

    fecha = models.DateField(default=timezone.now)
    tipo = models.CharField(max_length=10, choices=Tipos.choices)
    motivo = models.CharField(max_length=255, blank=True, null=True)
    responsable = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='movimientos'
    )

    def __str__(self):
        return f"Movimiento #{self.id} - {self.tipo} ({self.fecha})"

class DetalleMovimiento(models.Model):
    movimiento = models.ForeignKey(Movimiento, on_delete=models.CASCADE, related_name='detalles')
    componente = models.ForeignKey(Componente, on_delete=models.CASCADE, related_name='detalles_movimiento')
    cantidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.cantidad}x {self.componente.nombre}"