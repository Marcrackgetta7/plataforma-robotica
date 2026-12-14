from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='portal'), name='logout'),
    path('registro/', views.registro_view, name='registro'),
    path('terminos/', views.terminos_view, name='terminos'),
    path('privacidad/', views.privacidad_view, name='privacidad'),
    path('crear-usuario/', views.crear_usuario_admin_view, name='crear_usuario_admin'),
    path('primer-inicio/', views.primer_inicio_view, name='primer_inicio'),
]
