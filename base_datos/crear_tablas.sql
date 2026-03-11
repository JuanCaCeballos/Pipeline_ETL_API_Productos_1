-- Script SQL para crear tablas en PostgreSQL

CREATE TABLE IF NOT EXISTS tabla_productos (
    id INTEGER PRIMARY KEY,
    title VARCHAR(255),
    description TEXT,
    price FLOAT,
    category VARCHAR(100),
    rating FLOAT,
    stock INTEGER,
    categoria_precio VARCHAR(20),
    puntuacion_producto VARCHAR(20),
    estimacion_ingresos FLOAT
);

CREATE TABLE IF NOT EXISTS tabla_categorias (
    id SERIAL PRIMARY KEY,
    nombre_categoria VARCHAR(100) UNIQUE
);

CREATE TABLE IF NOT EXISTS tabla_metricas_productos (
    id SERIAL PRIMARY KEY,
    producto_id INTEGER REFERENCES tabla_productos(id),
    metricas JSONB
);
