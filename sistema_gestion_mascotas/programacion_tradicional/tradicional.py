# Sistema de gestión de mascotas - Programación tradicional

def registrar_mascota():
    """Solicita y devuelve los datos de una mascota."""
    print(" REGISTRO DE MASCOTA ")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")

    # Validar que la edad sea un número entero no negativo.
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra los datos registrados de la mascota."""
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} año(s)")


# Programa principal: utiliza variables y funciones, sin clases ni objetos.
if __name__ == "__main__":
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
