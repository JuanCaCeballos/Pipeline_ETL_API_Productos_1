# Proyecto de Ingeniería de Datos: Pipeline API

## Descripción
Este proyecto implementa un pipeline de datos que extrae información de una API pública, la transforma y la carga en una base de datos PostgreSQL para análisis. El flujo está orquestado con Apache Airflow y todo el stack es modular y profesional.

## Arquitectura del pipeline
- Extracción de datos desde API pública
- Transformación y limpieza con Pandas
- Carga en PostgreSQL
- Orquestación con Airflow
- Contenerización con Docker

## Flujo de datos
1. **Extracción**: Se obtienen datos de la API y se guardan en `/datos/crudos` en formato JSON.
2. **Transformación**: Se procesan los datos con Pandas, se limpian y  se guardan en `/datos/procesados` en formato CSV.
3. **Carga**: Los datos procesados se insertan en PostgreSQL.
4. **Orquestación**: Airflow ejecuta las tareas en orden.

## Herramientas
- Python
- Requests
- Pandas
- PostgreSQL
- SQL
- Apache Airflow
- Docker
- Logging en Python

## Instrucciones de ejecución
1. Clonar el repositorio.
2. Instalar las dependencias con `pip install -r requirements.txt`.
3. Levantar los servicios con `docker-compose up`.
4. Configurar variables de entorno en `configuracion/configuracion.py`.
5. Ejecutar el DAG de Airflow.

## Ejemplos de consultas SQL analíticas
- Productos más caros
- Precio promedio por categoría
- Productos con mejor calificación
- Distribución de productos por categoría

## Requisitos mínimos y advertencia

**Importante:** Para ejecutar correctamente Apache Airflow y Docker, se recomienda disponer de al menos 2 GB de RAM libre en el sistema. Si el contenedor de Airflow falla con código 137, es probable que sea por falta de memoria.

