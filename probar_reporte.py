
from models.reporte import Reporte
from datetime import date

print("================================")
print("       PRUEBA DE REPORTES")
print("================================")

hoy = date.today().isoformat()

resultado_dia = Reporte.obtener_ingresos_dia(hoy)

print("\nINGRESOS DE HOY")
print("Fecha:", hoy)
print("Total: S/", resultado_dia["total"])
print("Vehiculos atendidos:", resultado_dia["cantidad"])

anio = date.today().year
mes = date.today().month

resultado_mes = Reporte.obtener_ingresos_mes(anio, mes)

print("\nINGRESOS DEL MES")
print("Mes:", mes, "/", anio)
print("Total: S/", resultado_mes["total"])
print("Vehiculos atendidos:", resultado_mes["cantidad"])

print("\nMOVIMIENTOS FINALIZADOS")

movimientos = Reporte.listar_movimientos()

for movimiento in movimientos:
    print(
        movimiento["placa"],
        "|",
        movimiento["propietario"],
        "| S/",
        movimiento["tarifa_total"]
    )

print("\nPRUEBA FINALIZADA")
