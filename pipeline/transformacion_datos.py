"""
Script de transformación de datos.
Limpia, estandariza y enriquece los datos extraídos.
"""

import pandas as pd
import logging
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from configuracion.configuracion import RUTA_DATOS_CRUDOS, RUTA_DATOS_PROCESADOS, LOG_PATH

# Configuración de logging
logging.basicConfig(filename=LOG_PATH, level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s')

def transformar_datos():
    """Transforma los datos crudos y los guarda en CSV."""
    try:
        logging.info('Iniciando transformación de datos.')
        import json
        with open(RUTA_DATOS_CRUDOS, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        df = pd.DataFrame(datos['products'])

        # Eliminar valores nulos
        df = df.dropna()

        # Estandarizar nombres de columnas
        df.columns = [col.lower().replace(' ', '_') for col in df.columns]

        # Transformar tipos de datos
        df['price'] = df['price'].astype(float)
        df['rating'] = df['rating'].astype(float)

        # Crear nuevas columnas
        df['categoria_precio'] = pd.cut(df['price'], bins=[0,50,150,1000], labels=['bajo','medio','alto'])
        df['puntuacion_producto'] = pd.cut(df['rating'], bins=[0,2,4,5], labels=['baja','media','alta'])
        df['estimacion_ingresos'] = df['price'] * df['stock']

        os.makedirs(os.path.dirname(RUTA_DATOS_PROCESADOS), exist_ok=True)
        df.to_csv(RUTA_DATOS_PROCESADOS, index=False)
        logging.info('Datos transformados y guardados correctamente.')
    except Exception as e:
        logging.error(f'Error en la transformación de datos: {e}')
        raise

if __name__ == '__main__':
    transformar_datos()
