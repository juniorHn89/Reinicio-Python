# 2. Login basico (PSEUDOCODIGO CON VALIDACIONES)
# 1. Repetir hasta que la respuesta de usuario sea valida:
#       Pedir "Usuario correcto (s/n)"
#       Si es "s" o "n", convertir a True/False
#       Si no, mostrar "Respuesta invalida"
# 2. Repetir hasta que la respuesta de password sea valida:
#       Pedir "Password correcto (s/n)"
#       Si es "s" o "n", convertir a True/False
#       Si no, mostrar "Respuesta invalida"
# 3. Si usuario_correcto Y password_correcto:
#       Imprimir "Acceso concedido"
#    Si usuario_correcto Y NO password_correcto:
#       Imprimir "Contrasena incorrecta"
#    Si NO usuario_correcto:
#       Imprimir "Usuario no existe"

while True:
    respuesta_usuario = input("El usuario es correcto?: ").strip().lower()

    if respuesta_usuario in ("si", "sí", "s"):
        usuario_correcto = True
        break
    elif respuesta_usuario in ("no", "n"):
        usuario_correcto = False
        break
    else:
        print("Respuesta invalida")

while True:
    respuesta_password = input("Contraseña correcta?: ").strip().lower()

    if respuesta_password in ("si", "sí", "s"):
        password_correcta = True
        break
    elif respuesta_password in ("no", "n"):
        password_correcta = False
        break
    else:
        print("Respuesta invalida")

if usuario_correcto and password_correcta:
    print("Acceso concedido")
elif usuario_correcto and not password_correcta:
    print("Contrasena incorrecta")
elif not usuario_correcto:
    print("Usuario no existe")
