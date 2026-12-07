"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Grupo: 598
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

    Regla de negocio:
        - Si stock actual < stock mínimo -> pedir (stock mínimo - stock actual)
        - Si stock actual >= stock mínimo -> pedir 0
"""

# ---------------------------------------------------------------------------
# Constantes: posición de cada dato dentro de una fila de la matriz
# ---------------------------------------------------------------------------
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


# ---------------------------------------------------------------------------
# Funciones
# ---------------------------------------------------------------------------
def es_entero_no_negativo(valor):
    """R5: Devuelve True si el valor es un número entero mayor o igual a cero."""
    return isinstance(valor, int) and not isinstance(valor, bool) and valor >= 0


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    R3 y R4: Determina la cantidad exacta a pedir de un artículo.

    Parámetros:
        stock_actual (int): unidades disponibles actualmente.
        stock_minimo (int): unidades mínimas requeridas.

    Retorna:
        int: stock_minimo - stock_actual si hay faltante; 0 en otro caso.
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def mostrar_reporte(inventario):
    """
    R2 y R6: Recorre la matriz y muestra, para cada artículo, su nombre
    y la cantidad exacta que debe ser solicitada.
    """
    total_a_reabastecer = 0

    print("=" * 52)
    print("      REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<30}{'Cantidad a pedir':>20}")
    print("-" * 52)

    numero_fila = 0
    for articulo in inventario:
        numero_fila += 1
        nombre = articulo[COL_NOMBRE]
        stock_actual = articulo[COL_STOCK_ACTUAL]
        stock_minimo = articulo[COL_STOCK_MINIMO]

        # R5: validar los datos antes de calcular
        if not (es_entero_no_negativo(stock_actual)
                and es_entero_no_negativo(stock_minimo)):
            print(f"{nombre:<30}{'DATO INVÁLIDO':>20}")
            print(f"   -> Fila {numero_fila}: los stocks deben ser enteros "
                  f"no negativos.")
            continue

        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30}{cantidad_a_pedir:>20}")

        if cantidad_a_pedir > 0:
            total_a_reabastecer += 1

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {total_a_reabastecer}")
    print("=" * 52)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    # R1: matriz de inventario
    # Formato por fila: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Smartphone", 10, 30],
        ["A002", "Laptop", 5, 15],
        ["A003", "Audífonos inalámbricos", 10, 60],
        ["A004", "Smartwatch",25, 20],
        ["A005", "Batería portátil", 40, 40],
    ]

    mostrar_reporte(inventario)


main()
