# Definición de la clase Mascota.

class Mascota:
    """Representa una mascota y reúne sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print("\n--- INFORMACIÓN DE LA MASCOTA ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra un sonido representativo según la especie."""
        sonidos = {
            "perro": "¡Guau, guau!",
            "gato": "¡Miau!",
            "vaca": "¡Muuu!",
            "oveja": "¡Beeee!"
        }
        sonido = sonidos.get(self.especie.lower(), "Esta mascota tiene su propio sonido.")
        print(f"{self.nombre} dice: {sonido}")
