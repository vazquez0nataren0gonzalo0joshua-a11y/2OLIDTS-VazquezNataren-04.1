#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Capture e impresion de una matriz entera NxM.

Version: profesional

- Soporta argumentos de linea de comandos para filas y columnas.
- Valida la entrada del usuario y muestra la matriz con formato alineado.
"""

from typing import List, Tuple
import argparse
import sys


def parse_args() -> Tuple[int, int]:
    """Parsea argumentos de linea de comandos.

    Retorna una tupla (filas, columnas). Valores por defecto: 3x3.
    """
    parser = argparse.ArgumentParser(
        description="Captura e impresion de una matriz entera NxM.")
    parser.add_argument(
        "-r", "--rows", type=int, default=3, help="Numero de filas (por defecto: 3)")
    parser.add_argument(
        "-c", "--cols", type=int, default=3, help="Numero de columnas (por defecto: 3)")
    args = parser.parse_args()

    if args.rows <= 0 or args.cols <= 0:
        parser.error("Filas y columnas deben ser enteros positivos.")

    return args.rows, args.cols


def read_int(prompt: str) -> int:
    """Lee un entero del usuario, repitiendo hasta que la entrada sea valida."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrada invalida. Por favor ingrese un numero entero.")


def captura_arreglo(rows: int, cols: int) -> List[List[int]]:
    """Solicita al usuario los valores de una matriz de tamano rows x cols.

    Devuelve la matriz como una lista de listas de enteros.
    """
    matriz: List[List[int]] = [[0] * cols for _ in range(rows)]
    print("\nCaptura de valores para una matriz de {}x{}\n".format(rows, cols))

    for f in range(rows):
        for c in range(cols):
            prompt = f"Ingrese el valor para la posicion [{f}][{c}]: "
            matriz[f][c] = read_int(prompt)

    return matriz


def impresion(a: List[List[int]]) -> None:
    """Imprime la matriz con alineacion de columnas y encabezado."""
    if not a:
        print("Matriz vacia.")
        return

    rows = len(a)
    cols = len(a[0])

    # Determinar ancho por columna para alinear la salida
    ancho = max(len(str(el)) for row in a for el in row)

    print("\nLos valores de la matriz son:\n")
    for f in range(rows):
        for c in range(cols):
            print(str(a[f][c]).rjust(ancho), end=(" " if c < cols - 1 else ""))
        print()


def main() -> None:
    rows, cols = parse_args()
    matriz = captura_arreglo(rows, cols)
    impresion(matriz)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOperacion cancelada por el usuario.")
        sys.exit(1)
