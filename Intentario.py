# Fase 5 - Problema 3: Reabastecimiento de inventario

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz: [código, nombre, stock actual, stock mínimo]
inventario = [
    ["A001", "Cuaderno", 15, 30],
    ["A002", "Lapicero", 80, 50],
    ["A003", "Resaltador", 10, 25],
    ["A004", "Carpeta", 40, 40],
    ["A005", "Borrador", 5, 20],
    ["A006", "Regla", 60, 30],
]

print("INFORME DE REABASTECIMIENTO")
print("-" * 40)

for fila in inventario:
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad} unidades")
    