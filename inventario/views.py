# ruta: inventario/views.py
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.shortcuts import redirect, render, get_object_or_404

from .models import Componente, Movimiento, DetalleMovimiento
from .forms import ComponenteForm

def es_admin(user):
    return user.is_superuser or getattr(user, 'rol', '') == 'Admin'

@login_required
def registrar_movimiento_multiple(request):
    if getattr(request.user, 'rol', '') != 'Admin' and not request.user.is_superuser:
        messages.error(request, 'No tienes permisos para realizar movimientos de inventario.')
        return redirect('dashboard')

    componentes = Componente.objects.all().order_by('nombre')

    if request.method == 'POST':
        # 1. Datos globales del movimiento (Se toman 1 sola vez)
        tipo_movimiento = request.POST.get('tipo_movimiento')
        motivo = request.POST.get('motivo', '')
        
        # 2. Detalles dinámicos (Listas de componentes)
        componentes_ids = request.POST.getlist('componente_id')
        cantidades = request.POST.getlist('cantidad')

        if not componentes_ids:
            messages.error(request, "Debes seleccionar al menos un componente.")
            return redirect('registrar_movimiento')

        errores = []
        detalles_a_crear = []

        with transaction.atomic():
            # Crear la cabecera del movimiento 1 sola vez
            movimiento = Movimiento.objects.create(
                tipo=tipo_movimiento,
                motivo=motivo,
                responsable=request.user
            )

            hubo_error = False

            for i in range(len(componentes_ids)):
                comp_id = componentes_ids[i]
                try:
                    cant = int(cantidades[i])
                except (ValueError, TypeError, IndexError):
                    cant = 0

                if not comp_id or cant <= 0:
                    continue

                try:
                    componente = Componente.objects.get(pk=comp_id)

                    # Validar si hay stock suficiente
                    if tipo_movimiento == 'Salida' and componente.cantidad < cant:
                        errores.append(f"Stock insuficiente para '{componente.nombre}'. Disponible: {componente.cantidad}.")
                        hubo_error = True
                        continue

                    # Actualizar stock
                    factor = 1 if tipo_movimiento == 'Entrada' else -1
                    componente.cantidad += (cant * factor)
                    componente.save()

                    # Preparar el sub-elemento (detalle)
                    detalles_a_crear.append(DetalleMovimiento(
                        movimiento=movimiento,
                        componente=componente,
                        cantidad=cant
                    ))

                except Componente.DoesNotExist:
                    errores.append("Uno de los componentes seleccionados no existe.")
                    hubo_error = True

            # Si algo falló, se revierte toda la transacción en la base de datos
            if hubo_error:
                transaction.set_rollback(True)
            else:
                # Si todo está perfecto, guardamos los detalles en masa
                DetalleMovimiento.objects.bulk_create(detalles_a_crear)
                messages.success(request, f"¡Éxito! Se registró el movimiento con {len(detalles_a_crear)} componente(s).")
                return redirect('lista_componentes')

        # Si el código llega aquí es porque la transacción hizo rollback por algún error
        if errores:
            for err in set(errores):
                messages.error(request, err)

    return render(request, 'inventario/registrar_movimiento.html', {'componentes': componentes})

@login_required
def lista_componentes_view(request):
    componentes = Componente.objects.all().order_by('ubicacion', 'nombre')
    return render(request, 'inventario/lista_componentes.html', {'componentes': componentes})

@login_required
def detalle_componente(request, pk):
    componente = get_object_or_404(Componente, pk=pk)
    return render(request, 'inventario/detalle_componente.html', {'componente': componente})

@login_required
@user_passes_test(es_admin)
def editar_componente(request, pk):
    componente = get_object_or_404(Componente, pk=pk)
    
    if request.method == 'POST':
        form = ComponenteForm(request.POST, request.FILES, instance=componente)
        if form.is_valid():
            form.save()
            return redirect('detalle_componente', pk=componente.pk)
    else:
        form = ComponenteForm(instance=componente)
    
    return render(request, 'inventario/editar_componente.html', {'form': form, 'componente': componente})

@login_required
@user_passes_test(es_admin)
def exportar_inventario_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inventario"

    headers = ['Nombre', 'Cantidad de stock', 'Ubicación', 'Notas']
    ws.append(headers)

    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_num)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    componentes = Componente.objects.all().order_by('nombre')
    
    for comp in componentes:
        ws.append([
            comp.nombre,
            comp.cantidad,
            comp.ubicacion or 'Sin ubicación',
            getattr(comp, 'notas', '')
        ])

    for col in ws.columns:
        max_len = 0
        col_letter = openpyxl.utils.get_column_letter(col[0].column)
        for cell in col:
            val_str = str(cell.value or '')
            if len(val_str) > max_len:
                max_len = len(val_str)
        ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 45)

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="Inventario_Club.xlsx"'
    wb.save(response)
    
    return response