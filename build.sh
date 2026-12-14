#!/usr/bin/env bash
# ruta: build.sh
# Propósito: Le dice a Render qué comandos ejecutar cada vez que subimos código nuevo.

# Salir si ocurre un error
set -o errexit

# Instalar dependencias
pip install -r requirements.txt

# Recolectar archivos estáticos (CSS, JS)
python manage.py collectstatic --no-input

# Aplicar migraciones a la base de datos de producción
python manage.py migrate