# ruta: cronograma/models.py
# Propósito: Tabla para gestionar las actividades del club.

from django.db import models

class Actividad(models.Model):
    titulo = models.CharField(max_length=200)
    fecha = models.DateField()
    hora = models.CharField(max_length=100, help_text="Ej: 9:30 - 11:00")
    lugar = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    # NUEVO CAMPO:
    imagen = models.ImageField(upload_to='actividades/', blank=True, null=True, help_text="Sube una imagen")

    class Meta:
        verbose_name_plural = 'Actividades'

    def __str__(self):
        return f"{self.titulo} - {self.fecha}"