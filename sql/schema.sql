DROP VIEW IF EXISTS ventas;
DROP TABLE IF EXISTS ventas_raw;

CREATE TABLE ventas_raw (
  fecha TEXT, producto TEXT, categoria TEXT,
  region TEXT, cantidad INTEGER, precio_unitario REAL
);

-- Vista "limpia": descarta filas inválidas (región vacía o cantidad <= 0)
CREATE VIEW ventas AS
SELECT fecha, substr(fecha, 1, 7) AS mes, producto, categoria, region,
       cantidad, precio_unitario, cantidad * precio_unitario AS total
FROM ventas_raw
WHERE region <> '' AND cantidad > 0;
