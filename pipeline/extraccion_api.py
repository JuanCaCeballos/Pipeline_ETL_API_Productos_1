"""
Script de extracción de datos desde una API pública.
Obtiene datos de productos y los guarda en formato JSON.
"""

import requests
import logging
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from configuracion.configuracion import API_URL, RUTA_DATOS_CRUDOS, LOG_PATH

# Configuración de logging
logging.basicConfig(filename=LOG_PATH, level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s')

def extraer_datos_api():
    """Extrae datos de la API y los guarda en un archivo JSON."""
    try:
        logging.info('Iniciando extracción de datos desde la API paginada.')
        productos = []
        total = 0
        limit = 100
        skip = 0
        while True:
            url = f"{API_URL}?limit={limit}&skip={skip}"
            respuesta = requests.get(url)
            respuesta.raise_for_status()
            datos = respuesta.json()
            productos.extend(datos.get('products', []))
            total = datos.get('total', 0)
            skip += limit
            if skip >= total or not datos.get('products'):
                break
        # Generar datos sintéticos si no se alcanza el mínimo
        minimo = 1500
        if len(productos) < minimo:
            logging.info(f'Generando datos sintéticos para alcanzar {minimo} productos.')
            import random
            base = productos.copy()
            while len(productos) < minimo:
                prod = random.choice(base).copy()
                prod['id'] = len(productos) + 1
                prod['title'] += f" (sintético {prod['id']})"
                prod['price'] = round(prod['price'] * random.uniform(0.8, 1.2), 2)
                prod['rating'] = round(prod['rating'] * random.uniform(0.8, 1.2), 2)
                prod['stock'] = int(prod['stock'] * random.uniform(0.5, 1.5))
                productos.append(prod)
        logging.info(f'Total de productos extraídos y generados: {len(productos)}')
        os.makedirs(os.path.dirname(RUTA_DATOS_CRUDOS), exist_ok=True)
        with open(RUTA_DATOS_CRUDOS, 'w', encoding='utf-8') as f:
            import json
            json.dump({'products': productos, 'total': len(productos)}, f, ensure_ascii=False, indent=2)
        logging.info('Datos extraídos y guardados correctamente.')
    except Exception as e:
        logging.error(f'Error en la extracción de datos: {e}')
        raise

if __name__ == '__main__':
    extraer_datos_api()
