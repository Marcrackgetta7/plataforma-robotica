# ruta: inventario/forms.py
from django import forms
from .models import Componente

class ComponenteForm(forms.ModelForm):
    class Meta:
        model = Componente
        fields = [
            'nombre', 'cantidad', 'ubicacion', 'notas',
            'imagen', 'caracteristicas', 'funciones',
            'observaciones', 'precauciones'
        ]
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Motor DC'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Armario 1, Caja B'}),
            'notas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Notas adicionales...'}),
            'caracteristicas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'funciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'precauciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }