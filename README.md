# Dashboard de ventas con SQL y JavaScript

Mini proyecto de análisis de datos: un pipeline automatizado que carga datos de ventas, los limpia y analiza con **SQL**, y los muestra en un **dashboard web** hecho con **JavaScript** (Chart.js).

> Los datos son **sintéticos** (generados por `pipeline.py`), con filas inválidas a propósito para practicar limpieza.

## ¿Qué hace?
1. `pipeline.py` genera `data/ventas.csv` (1500 ventas, con datos faltantes e inválidos).
2. Lo carga en SQLite y ejecuta `sql/schema.sql` + `sql/queries.sql`.
3. Exporta los resultados a `docs/data.js`.
4. `docs/index.html` dibuja KPIs y gráficos (ingresos por mes, por categoría, top productos, participación por región).
5. Un **GitHub Action** (`.github/workflows/update.yml`) vuelve a correr todo cada lunes y actualiza el dashboard solo.

## SQL usado
`CREATE VIEW` para limpiar datos, `GROUP BY`, funciones de agregación, subconsultas y *window functions* (`SUM() OVER ()`) para el porcentaje por región.

## ¿Cómo correrlo?
```bash
python pipeline.py        # necesita Python 3, sin librerías extra
# abrir docs/index.html en el navegador
```

## Publicarlo online (GitHub Pages)
Settings → Pages → Branch `main` → carpeta `/docs`. El dashboard queda en `https://TU-USUARIO.github.io/dashboard-ventas-sql-js/`.

## Ideas para extenderlo
- Reemplazar los datos sintéticos por un dataset real (por ejemplo de datos.gob.ar).
- Exportar los resultados a Google Sheets con Apps Script.
- Agregar filtros por región o rango de fechas en el dashboard.
