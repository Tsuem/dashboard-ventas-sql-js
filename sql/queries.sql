-- name: kpis
SELECT COUNT(*) AS ventas,
       SUM(total) AS ingresos,
       ROUND(AVG(total)) AS ticket_promedio,
       (SELECT COUNT(*) FROM ventas_raw) - COUNT(*) AS filas_descartadas
FROM ventas;

-- name: ingresos_por_mes
SELECT mes, SUM(total) AS ingresos FROM ventas GROUP BY mes ORDER BY mes;

-- name: por_categoria
SELECT categoria, SUM(total) AS ingresos FROM ventas GROUP BY categoria ORDER BY ingresos DESC;

-- name: top_productos
SELECT producto, SUM(cantidad) AS unidades, SUM(total) AS ingresos
FROM ventas GROUP BY producto ORDER BY ingresos DESC LIMIT 5;

-- name: por_region
SELECT region, SUM(total) AS ingresos,
       ROUND(100.0 * SUM(total) / SUM(SUM(total)) OVER (), 1) AS porcentaje
FROM ventas GROUP BY region ORDER BY ingresos DESC;
