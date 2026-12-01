#Liseth Viteri Ecaluación Parcial 1 Cultura Digital

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números.

    Parámetros:
        numeros (list[float] | list[int]): Lista de valores numéricos.

    Retorna:
        float: Promedio aritmético de los números de la lista.

    Lanza:
        ValueError: Si la lista está vacía.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    datos = [8, 9, 10, 7]
    print("Promedio:", calcular_promedio(datos))
