def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b

import math

def potencia(base, exponente):
    return math.pow(base, exponente)

def raiz_cuadrada(n):
    if n < 0:
        return "Error: no existe raíz cuadrada real"
    return math.sqrt(n)