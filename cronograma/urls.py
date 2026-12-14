from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_actividades_view, name='lista_actividades'),
    path('<int:pk>/', views.detalle_actividad_view, name='detalle_actividad'),
    path('crear/', views.CrearActividadView.as_view(), name='crear_actividad'),
]