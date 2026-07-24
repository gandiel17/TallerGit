from operaciones import (
    suma,
    resta,
    multiplicacion,
    division,
    potencia,
    raiz_cuadrada
)

from historial import agregar_operacion, mostrar_historial

while True:
    print("\n===== CALCULADORA =====")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Ver historial")
    print("8. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "8":
        print("¡Hasta luego!")
        break

    elif opcion == "7":
        mostrar_historial()

    elif opcion in ["1", "2", "3", "4", "5"]:
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        if opcion == "1":
            resultado = suma(a, b)
            operacion = f"{a} + {b} = {resultado}"

        elif opcion == "2":
            resultado = resta(a, b)
            operacion = f"{a} - {b} = {resultado}"

        elif opcion == "3":
            resultado = multiplicacion(a, b)
            operacion = f"{a} * {b} = {resultado}"

        elif opcion == "4":
            resultado = division(a, b)
            operacion = f"{a} / {b} = {resultado}"

        elif opcion == "5":
            resultado = potencia(a, b)
            operacion = f"{a} ^ {b} = {resultado}"

        print("Resultado:", resultado)
        agregar_operacion(operacion)

    elif opcion == "6":
        n = float(input("Ingrese un número: "))
        resultado = raiz_cuadrada(n)
        operacion = f"√{n} = {resultado}"
        print("Resultado:", resultado)
        agregar_operacion(operacion)

    else:
        print("Opción no válida.")