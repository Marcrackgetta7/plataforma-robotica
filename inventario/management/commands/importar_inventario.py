# ruta: inventario/management/commands/importar_inventario.py
# Propósito: Script de consola para leer un CSV e insertarlo en PostgreSQL.

import csv
from django.core.management.base import BaseCommand
from inventario.models import Componente

class Command(BaseCommand):
    help = 'Importa componentes desde un archivo CSV al inventario'

    def add_arguments(self, parser):
        # Pedimos que se envíe la ruta del archivo al ejecutar el comando
        parser.add_argument('csv_file', type=str, help='Ruta al archivo CSV de inventario')

    def handle(self, *args, **kwargs):
        csv_file = kwargs['csv_file']

        try:
            # Usamos utf-8-sig para limpiar marcas invisibles que a veces deja Excel (BOM)
            with open(csv_file, mode='r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                
                creados = 0
                actualizados = 0

                for row in reader:
                    # 1. Extraer y limpiar datos (el .strip() quita espacios al inicio o final)
                    nombre = row.get('Componente', '').strip()
                    
                    if not nombre:
                        continue # Si la fila no tiene nombre, la saltamos
                    
                    # Convertir cantidad a número de forma segura
                    cantidad_str = row.get('Cantidad', '0').strip()
                    cantidad = int(cantidad_str) if cantidad_str.isdigit() else 0
                    
                    ubicacion = row.get('Ubicacion', '').strip()
                    notas = row.get('Notas', '').strip()

                    # 2. Insertar o actualizar en la Base de Datos
                    componente, created = Componente.objects.update_or_create(
                        nombre=nombre,
                        defaults={
                            'cantidad': cantidad,
                            'ubicacion': ubicacion,
                            'notas': notas
                        }
                    )

                    if created:
                        creados += 1
                    else:
                        actualizados += 1

            # Mensaje de éxito en la consola
            self.stdout.write(self.style.SUCCESS(f'¡Éxito! {creados} componentes nuevos creados y {actualizados} actualizados.'))
            
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'Error: No se encontró el archivo "{csv_file}". Revisa que la ruta y el nombre sean correctos.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ocurrió un error inesperado: {str(e)}'))