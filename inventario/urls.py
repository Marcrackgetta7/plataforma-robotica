# ruta: inventario/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('catalogo/', views.lista_componentes_view, name='lista_componentes'),
    # Cambiamos la vista a la de registro múltiple
    path('movimientos/nuevo/', views.registrar_movimiento_multiple, name='registrar_movimiento'),
    path('componente/<int:pk>/', views.detalle_componente, name='detalle_componente'),
    path('componente/<int:pk>/editar/', views.editar_componente, name='editar_componente'),
    # Nueva ruta de Excel protegida
    path('exportar-excel/', views.exportar_inventario_excel, name='exportar_inventario_excel'),
]