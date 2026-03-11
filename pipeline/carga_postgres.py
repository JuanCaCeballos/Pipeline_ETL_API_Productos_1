"""
Script de carga de datos en PostgreSQL.
Inserta los datos procesados en las tablas correspondientes.
"""

import pandas as pd
import psycopg2
import logging
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from configuracion.configuracion import (
    PG_HOST, PG_PORT, PG_USER, PG_PASSWORD, PG_DB,
    RUTA_DATOS_PROCESADOS, LOG_PATH
)

# Configuración de logging
logging.basicConfig(filename=LOG_PATH, level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s')

def cargar_datos_postgres():
    """Carga los datos procesados en PostgreSQL."""
    try:
        logging.info('Iniciando carga de datos en PostgreSQL.')
        df = pd.read_csv(RUTA_DATOS_PROCESADOS)
        conn = psycopg2.connect(
            host=PG_HOST,
            port=PG_PORT,
            user=PG_USER,
            password=PG_PASSWORD,
            dbname=PG_DB
        )
        cur = conn.cursor()
        # Insertar productos
        for _, row in df.iterrows():
            cur.execute(
                """
                INSERT INTO tabla_productos (id, title, description, price, category, rating, stock, categoria_precio, puntuacion_producto, estimacion_ingresos)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (
                    row['id'], row['title'], row['description'], row['price'],
                    row['category'], row['rating'], row['stock'],
                    row['categoria_precio'], row['puntuacion_producto'], row['estimacion_ingresos']
                )
            )
        conn.commit()
        cur.close()
        conn.close()
        logging.info('Datos cargados correctamente en PostgreSQL.')
    except Exception as e:
        logging.error(f'Error en la carga de datos: {e}')
        raise

if __name__ == '__main__':
    cargar_datos_postgres()
