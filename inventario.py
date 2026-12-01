
def calcular_pedido(actual, minimo):
    if actual < minimo:
        faltante = minimo - actual
        return faltante
    else:
        return 0

inventario = [
    ["01", "Cuadernos", 4, 10],
    ["02", "Lapiceros", 20, 15],
    ["03", "Borradores", 2, 8],
    ["04", "Reglas", 10, 10],
    ["05", "Marcadores", 3, 12]
]

print("--- REPORTE DE INVENTARIO ---")


for producto in inventario:
    nombre = producto[1]
    stock_actual = producto[2]
    stock_minimo = producto[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print("Producto:", nombre, "- Cantidad a pedir:", cantidad_pedir)
