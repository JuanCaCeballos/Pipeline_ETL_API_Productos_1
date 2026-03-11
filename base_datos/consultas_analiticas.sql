-- Consultas analíticas para análisis de productos

-- 1. Productos más caros
SELECT title, price FROM tabla_productos ORDER BY price DESC LIMIT 10;

-- 2. Precio promedio por categoría
SELECT category, AVG(price) AS precio_promedio FROM tabla_productos GROUP BY category;

-- 3. Productos con mejor calificación
SELECT title, rating FROM tabla_productos ORDER BY rating DESC LIMIT 10;

-- 4. Distribución de productos por categoría
SELECT category, COUNT(*) AS cantidad_productos FROM tabla_productos GROUP BY category ORDER BY cantidad_productos DESC;
