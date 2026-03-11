"""
DAG de Airflow para orquestar el pipeline de datos.
Ejecuta extracción, transformación y carga en orden.
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
sys.path.append('../pipeline')

from extraccion_api import extraer_datos_api
from transformacion_datos import transformar_datos
from carga_postgres import cargar_datos_postgres

with DAG(
    'pipeline_datos_api',
    description='Pipeline ETL de productos desde API pública',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    tarea_extraccion = PythonOperator(
        task_id='extraccion_api',
        python_callable=extraer_datos_api
    )

    tarea_transformacion = PythonOperator(
        task_id='transformacion_datos',
        python_callable=transformar_datos
    )

    tarea_carga = PythonOperator(
        task_id='carga_postgres',
        python_callable=cargar_datos_postgres
    )

    tarea_extraccion >> tarea_transformacion >> tarea_carga
