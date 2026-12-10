#!/usr/bin/env python3
"""Programa de bienvenida para la practica de Git y GitHub CLI."""


def saludar(nombre: str) -> str:
    """Devuelve un saludo personalizado."""
    return f"Hola, {nombre}. Bienvenido/a a Git y Python."


def main() -> None:
    nombre = input("Como te llamas? ").strip()
    if not nombre:
        print("No has escrito ningun nombre.")
        return
    print(saludar(nombre))
    print("Recuerda: cada cambio, un commit.")


if __name__ == "__main__":
    main()
