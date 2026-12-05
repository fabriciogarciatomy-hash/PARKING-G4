
from models.vehiculo import Vehiculo

print("===== PRUEBA DEL MODULO DE VEHICULOS =====")

vehiculo = Vehiculo(
    "ABC-123",
    "Juan Perez",
    "Automovil",
    "987654321"
)

try:
    vehiculo.registrar()
    print("Vehiculo registrado correctamente.")

except Exception as error:
    print("No se pudo registrar:", error)

print("\nVEHICULOS REGISTRADOS:")

for v in Vehiculo.listar():
    print(
        v["placa"],
        "-",
        v["propietario"],
        "-",
        v["tipo_vehiculo"]
    )
