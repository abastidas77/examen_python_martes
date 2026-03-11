import random

# Listas globales
usuarios_registrados = []
usuarios_servicio = []
datos_numericos = []

# Módulo: crear_usuarios()
def crear_usuarios():
    global usuarios_servicio
    for i in range(10):
        consumo = [random.uniform(50, 500) for _ in range(30)]  # 30 consumos aleatorios en KWH
        usuario = {
            "id": i + 1,
            "nombre": f"Usuario {i + 1}",
            "documento": f"12345678{i}",
            "estrato": random.randint(1, 6),
            "consumoEnergetico": consumo,
            "estado": "ACTIVO" if random.choice([True, False]) else "SUSPENDIDO"
        }
        usuarios_servicio.append(usuario)

# Módulo: registro(correo, password)
def registro(correo, password):
    usuario = {"correo": correo, "password": password}
    usuarios_registrados.append(usuario)
    print("Usuario registrado exitosamente.")

# Módulo: login()
def login():
    intentos = 3
    while intentos > 0:
        correo = input("Ingrese su correo: ")
        password = input("Ingrese su contraseña: ")
        for usuario in usuarios_registrados:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True
        intentos -= 1
        if intentos > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
        else:
            print("Cuenta bloqueada temporalmente")
            return False
    return False

# Módulo: ordenar_consumo(usuarios)
def ordenar_consumo(usuarios):
    usuarios.sort(key=lambda x: sum(x["consumoEnergetico"]))
    print("Usuarios ordenados por consumo de menor a mayor.")

# Módulo: generar_datos()
def generar_datos():
    global datos_numericos
    for _ in range(500):
        datos_numericos.append(random.uniform(0, 1000))  # 500 números aleatorios

# Módulo: menu()
def menu():
    while True:
        print("\nMenú:")
        print("1. Gestionar usuarios del servicio")
        print("2. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            print("\nUsuarios del servicio:")
            for usuario in usuarios_servicio:
                consumo_total = sum(usuario["consumoEnergetico"])
                print(f"ID: {usuario['id']}, Nombre: {usuario['nombre']}, Documento: {usuario['documento']}, Estrato: {usuario['estrato']}, Consumo Total: {consumo_total:.2f} KWH, Estado: {usuario['estado']}")
            print("\n¿Desea ordenar por consumo? (s/n)")
            ordenar = input().lower()
            if ordenar == "s":
                ordenar_consumo(usuarios_servicio)
                # Mostrar nuevamente después de ordenar
                print("\nUsuarios ordenados:")
                for usuario in usuarios_servicio:
                    consumo_total = sum(usuario["consumoEnergetico"])
                    print(f"ID: {usuario['id']}, Nombre: {usuario['nombre']}, Documento: {usuario['documento']}, Estrato: {usuario['estrato']}, Consumo Total: {consumo_total:.2f} KWH, Estado: {usuario['estado']}")
        elif opcion == "2":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

# Función principal
def main():
    crear_usuarios()
    generar_datos()
    print("Bienvenido al sistema de gestión de servicios públicos.")
    while True:
        print("\n1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            correo = input("Ingrese su correo: ")
            password = input("Ingrese su contraseña: ")
            registro(correo, password)
        elif opcion == "2":
            if login():
                menu()
                break
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
