# Sistema de gestión de mascotas

Proyecto desarrollado en Python para comparar la Programación Tradicional y la Programación Orientada a Objetos (POO). Ambos enfoques permiten registrar y mostrar el nombre, la especie y la edad de una mascota.

## Requisitos

- Python 3 instalado.
- Visual Studio Code u otro editor compatible con Python.

## Estructura del proyecto

```text
sistema_gestion_mascotas/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Programa 1: Programación tradicional

El archivo `programacion_tradicional/tradicional.py` utiliza variables y funciones para solicitar los datos por teclado y mostrar la información. No utiliza clases ni objetos.

Para ejecutarlo desde la carpeta principal:

```bash
python programacion_tradicional/tradicional.py
```

## Programa 2: Programación Orientada a Objetos

El archivo `programacion_poo/mascota.py` contiene la clase `Mascota`, sus atributos (`nombre`, `especie` y `edad`) y sus métodos (`mostrar_informacion()` y `hacer_sonido()`).

El archivo `programacion_poo/main.py` importa la clase, crea dos objetos y ejecuta sus métodos.

Para ejecutarlo desde la carpeta principal:

```bash
python programacion_poo/main.py
```

## Comparación de los enfoques

- **Programación tradicional:** organiza la solución mediante variables y funciones. Los datos se reciben y se pasan entre funciones.
- **Programación Orientada a Objetos:** agrupa los datos y comportamientos relacionados dentro de una clase. Cada objeto mantiene sus propios atributos y puede ejecutar sus métodos.
- **Abstracción:** la clase `Mascota` representa las características y acciones esenciales de una mascota sin necesitar modelar todos los detalles del mundo real.

## Publicar el proyecto en GitHub

1. Inicia sesión en GitHub y crea un repositorio público llamado `sistema-gestion-mascotas`.
2. Descomprime el proyecto y abre la carpeta `sistema_gestion_mascotas` en Visual Studio Code.
3. Abre la terminal en esa carpeta y ejecuta:

```bash
git init
git add .
git commit -m "Agregar sistema de gestion de mascotas"
git branch -M main
git remote add origin https://github.com/USUARIO/sistema-gestion-mascotas.git
git push -u origin main
```

4. Sustituye `USUARIO` por tu nombre de usuario de GitHub.
5. Copia el enlace público del repositorio para entregarlo en la plataforma.
