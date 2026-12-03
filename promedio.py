def calcular_promedio(numeros):
    """Calcula el promedio (media aritmética) de una lista de números.

    Args:
        numeros (list[float | int]): Lista de valores numéricos.

    Returns:
        float: Promedio de los valores de la lista.

    Raises:
        ValueError: Si la lista está vacía.
        TypeError: Si algún elemento no es numérico.

    Example:
        >>> calcular_promedio([10, 20, 30])
        20.0
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    if not all(isinstance(n, (int, float)) for n in numeros):
        raise TypeError("Todos los elementos deben ser numéricos.")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    datos = [8, 9.5, 7, 10, 6.5]
    print(f"Promedio: {calcular_promedio(datos):.2f}")  # Promedio: 8.20
