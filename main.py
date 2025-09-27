import funciones

def programa_principal():
    print("=== Calculadora de Promedio de Notas ===")

    cantidad = int(input("¿Cuantas notas quiere ingresar? "))

    notas = []
    for i in range(cantidad):
        nota = float(input(f"Ingrese la nota {i+1}: "))
        notas.append(nota)

    promedio = funciones.calcular_promedio(notas)

    print("\nNotas ingresadas:", notas)
    print(f"Promedio final: {promedio:.2f}")

if __name__ == "__main__":
    programa_principal()    

