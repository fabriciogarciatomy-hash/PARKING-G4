
from database import conectar

conexion = conectar()

print("\n===== VERIFICACION DE BASE DE DATOS =====")

tablas = conexion.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

print("\nTABLAS ENCONTRADAS:")

for tabla in tablas:
    print("-", tabla["name"])

cantidad = conexion.execute("""
    SELECT COUNT(*) FROM espacios
""").fetchone()[0]

print("\nESPACIOS REGISTRADOS:", cantidad)

conexion.close()

print("\nVERIFICACION FINALIZADA.")
