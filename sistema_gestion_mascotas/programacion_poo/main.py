# Programa principal del sistema de gestión de mascotas.
from mascota import Mascota


if __name__ == "__main__":
    # Creación de dos objetos de la clase Mascota.
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Uso de los métodos de cada objeto.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
