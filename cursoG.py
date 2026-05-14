import random
import string

historial = []

def evaluar_password(password):
    puntuacion = 0

    if len(password) >= 8:
        puntuacion += 1

    if any(c.isupper() for c in password):
        puntuacion += 1

    if any(c.islower() for c in password):
        puntuacion += 1

    if any(c.isdigit() for c in password):
        puntuacion += 1

    if any(c in string.punctuation for c in password):
        puntuacion += 1

    niveles = {
        1: "Muy Débil",
        2: "Débil",
        3: "Media",
        4: "Fuerte",
        5: "Muy Fuerte"
    }

    return niveles.get(puntuacion, "Muy Débil")


def generar_password(longitud=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(caracteres) for _ in range(longitud))

    return password


while True:
    print("\n=== ANALIZADOR DE CONTRASEÑAS ===")
    print("1. Evaluar contraseña")
    print("2. Generar contraseña segura")
    print("3. Ver historial")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        password = input("Ingrese una contraseña: ")
        nivel = evaluar_password(password)

        historial.append((password, nivel))

        print(f"Nivel de seguridad: {nivel}")

    elif opcion == "2":
        longitud = int(input("Longitud de la contraseña: "))
        nueva = generar_password(longitud)

        historial.append((nueva, "Generada"))

        print(f"Contraseña segura: {nueva}")

    elif opcion == "3":
        print("\n=== HISTORIAL ===")

        for dato in historial:
            print(dato)

    elif opcion == "4":
        with open("historial.txt", "w") as archivo:
            for dato in historial:
                archivo.write(f"{dato}\n")

        print("Historial guardado.")
        break

    else:
        print("Opción inválida")