import re

from django import forms

from .models import ConfiguracionPortal, Logro, Usuario


class AdminCrearUsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'rol']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'rol': forms.Select(attrs={'class': 'form-control'}),
        }


class PrimerInicioForm(forms.Form):
    """Valida el cambio obligatorio de clave en el primer acceso."""

    nueva_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Nueva Contrasena'}),
        label='Nueva Contrasena',
    )
    confirmar_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirmar Contrasena'}),
        label='Confirmar Contrasena',
    )
    acepta_terminos = forms.BooleanField(
        required=True,
        label='Acepto los terminos y condiciones',
        widget=forms.CheckboxInput(attrs={'class': 'custom-control-input'}),
    )
    acepta_privacidad = forms.BooleanField(
        required=True,
        label='Acepto la politica de privacidad',
        widget=forms.CheckboxInput(attrs={'class': 'custom-control-input'}),
    )

    def clean_nueva_password(self):
        password = self.cleaned_data.get('nueva_password')

        if len(password) < 8:
            raise forms.ValidationError('La contrasena debe tener al menos 8 caracteres.')
        if not re.search(r'\d', password):
            raise forms.ValidationError('La contrasena debe contener al menos un numero.')
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError('La contrasena debe contener al menos una letra mayuscula.')
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError('La contrasena debe contener al menos una letra minuscula.')
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise forms.ValidationError('La contrasena debe contener al menos un simbolo especial, por ejemplo @ o #.')

        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('nueva_password')
        password_confirm = cleaned_data.get('confirmar_password')

        if password and password_confirm and password != password_confirm:
            self.add_error('confirmar_password', 'Las contrasenas no coinciden.')

        return cleaned_data


class LogroForm(forms.ModelForm):
    class Meta:
        model = Logro
        fields = ['titulo', 'contenido', 'imagen_portada']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. 1er Lugar en Batalla de Robots'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'id': 'summernote'}),
            'imagen_portada': forms.FileInput(attrs={'class': 'form-control-file'}),
        }


class ConfiguracionPortalForm(forms.ModelForm):
    """Expone solo los bloques editables del portal publico."""

    class Meta:
        model = ConfiguracionPortal
        fields = ['bienvenida', 'historia']
        widgets = {
            'bienvenida': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'historia': forms.Textarea(attrs={'class': 'form-control', 'id': 'summernote_historia'}),
        }
