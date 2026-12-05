
from models.estacionamiento import Estacionamiento

print("\n===== PRUEBA DEL ESTACIONAMIENTO G4 =====")

# CONSULTAR DISPONIBILIDAD
resumen = Estacionamiento.obtener_resumen()

print("\nESTADO INICIAL:")
print("Total de espacios:", resumen["total"])
print("Ocupados:", resumen["ocupados"])
print("Disponibles:", resumen["disponibles"])

# REGISTRAR INGRESO
try:
    ingreso = Estacionamiento.registrar_entrada("XYZ-456")

    print("\nINGRESO REGISTRADO:")
    print("Placa:", ingreso["placa"])
    print("Espacio asignado:", ingreso["espacio"])
    print("Fecha de entrada:", ingreso["fecha_entrada"])

except ValueError as error:
    print("\nERROR DE INGRESO:", error)

# CONSULTAR DISPONIBILIDAD
resumen = Estacionamiento.obtener_resumen()

print("\nESTADO DESPUES DEL INGRESO:")
print("Ocupados:", resumen["ocupados"])
print("Disponibles:", resumen["disponibles"])

# REGISTRAR SALIDA
try:
    salida = Estacionamiento.registrar_salida("XYZ-456")

    print("\nSALIDA REGISTRADA:")
    print("Placa:", salida["placa"])
    print("Espacio liberado:", salida["espacio"])
    print("Horas cobradas:", salida["horas"])
    print("TOTAL A PAGAR: S/", salida["total"])

except ValueError as error:
    print("\nERROR DE SALIDA:", error)

# ESTADO FINAL
resumen = Estacionamiento.obtener_resumen()

print("\nESTADO FINAL:")
print("Ocupados:", resumen["ocupados"])
print("Disponibles:", resumen["disponibles"])

print("\n===== FIN DE LA PRUEBA =====")
