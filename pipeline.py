"""Pipeline: genera datos de ejemplo -> carga en SQLite -> ejecuta SQL -> exporta docs/data.js"""
import csv, json, random, re, sqlite3
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).parent
CSV = ROOT / "data" / "ventas.csv"
PRODUCTOS = [("Cuaderno", "Papelería", 1200), ("Lapicera", "Papelería", 600),
             ("Mochila", "Accesorios", 18500), ("Termo", "Accesorios", 14200),
             ("Auriculares", "Tecnología", 25000), ("Mouse", "Tecnología", 9800)]
REGIONES = ["Córdoba", "Buenos Aires", "Santa Fe", "Mendoza"]


def generar_csv(n=1500):
    """Datos sintéticos, con algunas filas inválidas a propósito para practicar limpieza."""
    random.seed(42)
    with open(CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fecha", "producto", "categoria", "region", "cantidad", "precio_unitario"])
        for _ in range(n):
            dia = date(2025, 1, 1) + timedelta(days=random.randint(0, 364))
            prod, cat, precio = random.choice(PRODUCTOS)
            region, cant = random.choice(REGIONES), random.randint(1, 5)
            if random.random() < 0.03: region = ""   # dato faltante
            if random.random() < 0.02: cant = -1     # cantidad inválida
            w.writerow([dia.isoformat(), prod, cat, region, cant, precio])


def cargar_db(con):
    con.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
    with open(CSV, encoding="utf-8") as f:
        filas = [(r["fecha"], r["producto"], r["categoria"], r["region"],
                  int(r["cantidad"]), float(r["precio_unitario"])) for r in csv.DictReader(f)]
    con.executemany("INSERT INTO ventas_raw VALUES (?,?,?,?,?,?)", filas)


def correr_queries(con):
    texto = (ROOT / "sql" / "queries.sql").read_text(encoding="utf-8")
    out = {}
    for nombre, sql in re.findall(r"-- name: (\w+)\n(.*?)(?=\n-- name:|\Z)", texto, re.S):
        out[nombre] = [dict(r) for r in con.execute(sql)]
    return out


if __name__ == "__main__":
    generar_csv()
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    cargar_db(con)
    datos = correr_queries(con)
    datos["generado"] = datetime.now().strftime("%d/%m/%Y %H:%M")
    (ROOT / "docs" / "data.js").write_text(
        "window.DATA = " + json.dumps(datos, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("OK ->", datos["kpis"][0])
