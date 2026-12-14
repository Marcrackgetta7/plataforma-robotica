# ruta: usuarios/middleware.py
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages

class ForzarConfiguracionMiddleware:
    """
    Middleware que intercepta las peticiones de los usuarios autenticados
    para forzarlos a cambiar su contraseña y aceptar los términos 
    en su primer inicio de sesión.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        
        # 🚨 LA REGLA DE EXCEPCIÓN: Dejar pasar los estáticos, multimedia y el PING del robot
        # Esto evita que Neon.tech se despierte innecesariamente.
        if request.path.startswith('/static/') or request.path.startswith('/media/') or request.path == '/ping/':
            return self.get_response(request)

        # Validación del usuario autenticado
        if request.user.is_authenticated:
            # Rutas a las que el usuario sí puede acceder aunque no haya configurado su cuenta
            rutas_permitidas = [
                reverse('primer_inicio'),
                reverse('logout'),
            ]
            
            # Si tiene la bandera de 'debe_cambiar_password' activa y no está en una ruta permitida, lo redirigimos
            if getattr(request.user, 'debe_cambiar_password', False) and request.path not in rutas_permitidas:
                messages.warning(request, 'Por seguridad, debes cambiar tu contraseña temporal y aceptar los términos antes de continuar.')
                return redirect('primer_inicio')

        return self.get_response(request)