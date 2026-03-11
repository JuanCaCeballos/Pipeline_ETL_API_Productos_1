"""
Archivo de configuración del pipeline de datos.
Define variables de entorno y parámetros globales.
"""

import os

# Variables de entorno
API_URL = os.getenv('API_URL', 'https://dummyjson.com/products')
RUTA_DATOS_CRUDOS = os.getenv('RUTA_DATOS_CRUDOS', '../datos/crudos/productos.json')
RUTA_DATOS_PROCESADOS = os.getenv('RUTA_DATOS_PROCESADOS', '../datos/procesados/productos_procesados.csv')

# Configuración de PostgreSQL
PG_HOST = os.getenv('PG_HOST', 'localhost')
PG_PORT = os.getenv('PG_PORT', '5432')
PG_USER = os.getenv('PG_USER', 'usuario')
PG_PASSWORD = os.getenv('PG_PASSWORD', 'password')
PG_DB = os.getenv('PG_DB', 'productos_db')

# Configuración de logging
LOG_PATH = os.getenv('LOG_PATH', '../logs/pipeline.log')
