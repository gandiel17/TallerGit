historial = []

def agregar_operacion(texto):
    historial.append(texto)

def mostrar_historial():
    if not historial:
        print("No hay operaciones registradas.")
    else:
        for op in historial:
            print(op)