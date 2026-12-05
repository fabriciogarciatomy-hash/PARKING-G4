
from models.usuario import Usuario

print("===== PRUEBA DEL MODELO DE USUARIOS =====")

# Registrar un usuario de prueba
resultado, mensaje = Usuario.registrar(
    "operador_prueba",
    "123456",
    "Operador"
)

print("Registro:", mensaje)

# Validar inicio de sesión
usuario = Usuario.validar_login(
    "operador_prueba",
    "123456"
)

if usuario:
    print("LOGIN CORRECTO")
    print("Usuario:", usuario["nombre_usuario"])
    print("Rol:", usuario["rol"])
else:
    print("LOGIN INCORRECTO")

print("===== FIN DE LA PRUEBA =====")
